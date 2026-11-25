//! GEE OKAY CHALLENGED CHAMPIONS — Core Scheduling Logic (Rust)
//!
//! This module provides the core shift scheduling algorithms:
//! - Conflict detection (overlaps, understaffing, overwork)
//! - Schedule optimization (minimize conflicts, balance workload)
//! - RiverML-compatible adaptation tracking
//!
//! Cross-reference: mirrors the logic in web_app.py's conflict detection
//! and the algos/ modules.

use serde::{Deserialize, Serialize};
use std::collections::{HashMap, HashSet};

// ======================================================================
// Types
// ======================================================================

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct Shift {
    pub shift_uuid: String,
    pub event_uuid: String,
    pub agent_uuid: String,
    pub role: String,
    pub zone: String,
    pub shift_start: String,  // ISO 8601
    pub shift_end: String,    // ISO 8601
    pub status: String,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct Agent {
    pub agent_uuid: String,
    pub event_uuid: String,
    pub name: String,
    pub roles: Vec<String>,
    pub max_hours_per_shift: f64,
    pub max_hours_total: f64,
    pub is_active: bool,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct Event {
    pub event_uuid: String,
    pub event_name: String,
    pub roles_required: HashMap<String, RoleRequirement>,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct RoleRequirement {
    pub count: i32,
    pub priority: String,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct Conflict {
    pub conflict_type: ConflictType,
    pub severity: Severity,
    pub message: String,
    pub agent_uuid: Option<String>,
    pub agent_name: Option<String>,
    pub shift_uuid: Option<String>,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub enum ConflictType {
    Overlap,
    Understaffing,
    Overwork,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub enum Severity {
    Critical,
    High,
    Medium,
    Low,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct ScheduleOptimizationResult {
    pub original_conflicts: usize,
    pub resolved_conflicts: usize,
    pub remaining_conflicts: usize,
    pub adaptations_applied: Vec<String>,
    pub optimized_shifts: Vec<Shift>,
}

// ======================================================================
// Conflict Detection
// ======================================================================

/// Detect all conflicts in a set of shifts and agents.
/// Cross-reference: matches Flask `/api/events/<uuid>/conflicts` logic.
pub fn detect_conflicts(shifts: &[Shift], agents: &[Agent], event: &Event) -> Vec<Conflict> {
    let mut conflicts: Vec<Conflict> = Vec::new();
    let agent_map: HashMap<&str, &Agent> = agents.iter().map(|a| (a.agent_uuid.as_str(), a)).collect();

    // 1. Overlap detection
    let mut seen_pairs: HashSet<(String, String)> = HashSet::new();
    for (i, s1) in shifts.iter().enumerate() {
        for s2 in shifts.iter().skip(i + 1) {
            if s1.agent_uuid != s2.agent_uuid {
                continue;
            }
            if s1.shift_uuid == s2.shift_uuid {
                continue;
            }
            if times_overlap(&s1.shift_start, &s1.shift_end, &s2.shift_start, &s2.shift_end) {
                let pair = if s1.shift_uuid < s2.shift_uuid {
                    (s1.shift_uuid.clone(), s2.shift_uuid.clone())
                } else {
                    (s2.shift_uuid.clone(), s1.shift_uuid.clone())
                };
                if seen_pairs.insert(pair) {
                    let agent_name = agent_map.get(s1.agent_uuid.as_str())
                        .map(|a| a.name.clone())
                        .unwrap_or_else(|| "Unknown".to_string());
                    conflicts.push(Conflict {
                        conflict_type: ConflictType::Overlap,
                        severity: Severity::High,
                        message: format!("{} has overlapping shifts ({} / {})", agent_name, s1.role, s2.role),
                        agent_uuid: Some(s1.agent_uuid.clone()),
                        agent_name: Some(agent_name),
                        shift_uuid: Some(s1.shift_uuid.clone()),
                    });
                }
            }
        }
    }

    // 2. Understaffing detection
    let mut role_counts: HashMap<&str, i32> = HashMap::new();
    for shift in shifts {
        if shift.status != "dropped" && shift.status != "replaced" {
            *role_counts.entry(shift.role.as_str()).or_insert(0) += 1;
        }
    }

    for (role_name, req) in &event.roles_required {
        let assigned = role_counts.get(role_name.as_str()).copied().unwrap_or(0);
        if assigned < req.count {
            conflicts.push(Conflict {
                conflict_type: ConflictType::Understaffing,
                severity: if req.priority == "critical" { Severity::Critical } else { Severity::Medium },
                message: format!("Role '{}' needs {}, has {}", role_name, req.count, assigned),
                agent_uuid: None,
                agent_name: None,
                shift_uuid: None,
            });
        }
    }

    // 3. Overwork detection
    for agent in agents {
        if !agent.is_active {
            continue;
        }
        let total_hours: f64 = shifts.iter()
            .filter(|s| s.agent_uuid == agent.agent_uuid && s.status != "dropped" && s.status != "replaced")
            .map(|s| hours_between(&s.shift_start, &s.shift_end))
            .sum();

        if total_hours > agent.max_hours_total {
            conflicts.push(Conflict {
                conflict_type: ConflictType::Overwork,
                severity: Severity::Medium,
                message: format!("{} assigned {:.1}h (max {})", agent.name, total_hours, agent.max_hours_total),
                agent_uuid: Some(agent.agent_uuid.clone()),
                agent_name: Some(agent.name.clone()),
                shift_uuid: None,
            });
        }
    }

    conflicts
}

// ======================================================================
// Schedule Optimization
// ======================================================================

/// Optimize a schedule by resolving conflicts.
/// Uses greedy re-assignment: reassign overlapping shifts to available agents.
/// Returns the optimized schedule + adaptation log.
pub fn optimize_schedule(
    shifts: &[Shift],
    agents: &[Agent],
    event: &Event,
) -> ScheduleOptimizationResult {
    let initial_conflicts = detect_conflicts(shifts, agents, event);
    let mut optimized = shifts.to_vec();
    let mut adaptations: Vec<String> = Vec::new();

    let agent_map: HashMap<&str, &Agent> = agents.iter().map(|a| (a.agent_uuid.as_str(), a)).collect();

    // Resolve overlaps: find an alternative agent for overlapping shifts
    let overlap_conflicts: Vec<&Conflict> = initial_conflicts.iter()
        .filter(|c| matches!(c.conflict_type, ConflictType::Overlap))
        .collect();

    for conflict in &overlap_conflicts {
        if let Some(shift_uuid) = &conflict.shift_uuid {
            // Find the shift
            if let Some(shift_idx) = optimized.iter().position(|s| &s.shift_uuid == shift_uuid) {
                let shift = &optimized[shift_idx];
                // Find an available agent with matching role
                let available = find_available_agent(
                    &shift.role,
                    &shift.shift_start,
                    &shift.shift_end,
                    &optimized,
                    agents,
                );
                if let Some(new_agent) = available {
                    adaptations.push(format!(
                        "Reassigned shift {} from agent {} to agent {}",
                        shift.shift_uuid,
                        agent_map.get(shift.agent_uuid.as_str())
                            .map(|a| a.name.as_str()).unwrap_or("?"),
                        new_agent.name,
                    ));
                    optimized[shift_idx].agent_uuid = new_agent.agent_uuid.clone();
                }
            }
        }
    }

    let final_conflicts = detect_conflicts(&optimized, agents, event);

    ScheduleOptimizationResult {
        original_conflicts: initial_conflicts.len(),
        resolved_conflicts: initial_conflicts.len().saturating_sub(final_conflicts.len()),
        remaining_conflicts: final_conflicts.len(),
        adaptations_applied: adaptations,
        optimized_shifts: optimized,
    }
}

// ======================================================================
// RiverML Adaptation Tracker
// ======================================================================

/// Tracks adaptation events for RiverML learning.
/// Cross-reference: mirrors RiverML learner in luci_learning_slice.py.
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct AdaptationEvent {
    pub timestamp: String,
    pub adaptation_type: String,
    pub trigger: String,
    pub outcome: String,
    pub score_delta: f64,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct RiverMLLearner {
    pub total_adaptations: u64,
    pub adaptation_history: Vec<AdaptationEvent>,
    pub learning_rate: f64,
}

impl RiverMLLearner {
    pub fn new(learning_rate: f64) -> Self {
        RiverMLLearner {
            total_adaptations: 0,
            adaptation_history: Vec::new(),
            learning_rate,
        }
    }

    /// Record an adaptation and return the confidence delta.
    pub fn adapt(&mut self, event: AdaptationEvent) -> f64 {
        self.total_adaptations += 1;
        let confidence = self.learning_rate * (1.0 / (1.0 + self.total_adaptations as f64));
        self.adaptation_history.push(event);
        confidence
    }

    /// Get adaptation velocity (adaptations per call over recent history).
    pub fn velocity(&self) -> f64 {
        if self.adaptation_history.is_empty() {
            return 0.0;
        }
        self.total_adaptations as f64 / self.adaptation_history.len() as f64
    }
}

// ======================================================================
// Helpers
// ======================================================================

/// Check if two time ranges overlap.
fn times_overlap(start1: &str, end1: &str, start2: &str, end2: &str) -> bool {
    // Simple string comparison works for ISO 8601
    start1 < end2 && end1 > start2
}

/// Calculate hours between two ISO 8601 timestamps.
fn hours_between(start: &str, end: &str) -> f64 {
    // Parse ISO 8601 and compute difference
    if let (Ok(dt1), Ok(dt2)) = (
        chrono::DateTime::parse_from_rfc3339(start),
        chrono::DateTime::parse_from_rfc3339(end),
    ) {
        let duration = dt2 - dt1;
        duration.num_seconds() as f64 / 3600.0
    } else if let (Ok(dt1), Ok(dt2)) = (
        chrono::NaiveDateTime::parse_from_str(start, "%Y-%m-%dT%H:%M:%S"),
        chrono::NaiveDateTime::parse_from_str(end, "%Y-%m-%dT%H:%M:%S"),
    ) {
        let duration = dt2 - dt1;
        duration.num_seconds() as f64 / 3600.0
    } else {
        0.0
    }
}

/// Find an available agent for a given role and time slot.
fn find_available_agent<'a>(
    role: &str,
    shift_start: &str,
    shift_end: &str,
    current_shifts: &[Shift],
    agents: &'a [Agent],
) -> Option<&'a Agent> {
    for agent in agents {
        if !agent.is_active {
            continue;
        }
        if !agent.roles.iter().any(|r| r == role) {
            continue;
        }
        // Check if agent has conflicting shift
        let has_conflict = current_shifts.iter().any(|s| {
            s.agent_uuid == agent.agent_uuid
            && s.status != "dropped"
            && s.status != "replaced"
            && times_overlap(&s.shift_start, &s.shift_end, shift_start, shift_end)
        });
        if !has_conflict {
            return Some(agent);
        }
    }
    None
}

// ======================================================================
// Tests
// ======================================================================

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_hours_between() {
        let h = hours_between("2026-06-25T08:00:00+00:00", "2026-06-25T16:00:00+00:00");
        assert!((h - 8.0).abs() < 0.1);
    }

    #[test]
    fn test_times_overlap() {
        assert!(times_overlap("2026-06-25T08:00:00", "2026-06-25T12:00:00",
                              "2026-06-25T10:00:00", "2026-06-25T14:00:00"));
        assert!(!times_overlap("2026-06-25T08:00:00", "2026-06-25T10:00:00",
                               "2026-06-25T12:00:00", "2026-06-25T14:00:00"));
    }

    #[test]
    fn test_detect_overlaps() {
        let shifts = vec![
            Shift {
                shift_uuid: "s1".into(), event_uuid: "e1".into(),
                agent_uuid: "a1".into(), role: "security".into(),
                zone: "main".into(),
                shift_start: "2026-06-25T08:00:00".into(),
                shift_end: "2026-06-25T16:00:00".into(),
                status: "scheduled".into(),
            },
            Shift {
                shift_uuid: "s2".into(), event_uuid: "e1".into(),
                agent_uuid: "a1".into(), role: "security".into(),
                zone: "gate".into(),
                shift_start: "2026-06-25T12:00:00".into(),
                shift_end: "2026-06-25T20:00:00".into(),
                status: "scheduled".into(),
            },
        ];
        let agents = vec![
            Agent {
                agent_uuid: "a1".into(), event_uuid: "e1".into(),
                name: "Alice".into(), roles: vec!["security".into()],
                max_hours_per_shift: 8.0, max_hours_total: 40.0, is_active: true,
            },
        ];
        let event = Event {
            event_uuid: "e1".into(),
            event_name: "Test".into(),
            roles_required: HashMap::new(),
        };

        let conflicts = detect_conflicts(&shifts, &agents, &event);
        assert!(conflicts.iter().any(|c| matches!(c.conflict_type, ConflictType::Overlap)));
    }
}
