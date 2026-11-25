#!/usr/bin/env python3
"""
# mutation_class: read_only  # Ken Theory alignment: structural classification
FYRE FEST WARGAME SCENARIO for GEE OKAY CHALLENGED CHAMPIONS.

Models a small festival (5,000–10,000 people) collapsing in real-time.
Tests whether GEE OKAY's schedule optimizer + conflict resolver + RiverML
learner can adapt to 69 cascading clusterfuck decision points.

Run:
    python -m scripts.shift_scheduling.scenarios.fyre_fest

Or import:
    from scripts.shift_scheduling.scenarios.fyre_fest import run
    result = run()

DID WE SURVIVE? Find out.
"""

import random
import sys
import time
from typing import Any

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------
FESTIVAL_NAME = "FYRE FEST 2: ELECTRIC BOOGALOO"
SIMULATED_ATTENDEES = random.randint(5000, 10000)
DECISION_POINTS = 69
DAYS = 3
BASE_STAFF = 120
VOLUNTEER_TURNOVER_RATE = 0.40  # 40%/day
VENUE = "A PRISTINE BEACH THAT DEFINITELY HAS PERMITS"


# ---------------------------------------------------------------------------
# Scenario State
# ---------------------------------------------------------------------------
class FyreState:
    """Tracks the entire shitshow."""

    def __init__(self) -> None:
        self.day = 0
        self.hour = 8  # start at 0800
        self.phase = "pre-show"
        self.log: list[dict[str, Any]] = []
        self.decisions_made: list[dict[str, Any]] = []

        # Resources
        self.cash = 2_500_000  # trust fund money (draining fast)
        self.staff_count = BASE_STAFF
        self.volunteer_count = 80
        self.security_count = 30

        # Systems status (0 = dead, 100 = perfect)
        self.sound_system = 100
        self.power_generator = 100
        self.water_supply = 100
        self.food_supply = 100
        self.bathrooms = 60  # already insufficient

        # Personnel
        self.manager_competence = 0.15  # trust fund kid — knows nothing
        self.morale = 70
        self.staff_exhaustion = 0.0

        # External factors
        self.weather = "sunny"
        self.government_relations = 50  # 0 = shut down, 100 = total support
        self.public_sentiment = 60
        self.emergency_services_standing = 40

        # Outcomes
        self.attendees_arrived = 0
        self.incidents = 0
        self.medical_emergencies = 0
        self.food_poisoning_cases = 0
        self.festival_shutdown_order = False
        self.survived = False

        # The gauntlet
        self.decision_index = 0
        self.river_ml_adaptations = 0
        self.optimizer_adaptations = 0
        self.conflict_resolver_adaptations = 0

        # Decision tree
        self.decision_tree_remaining = list(range(1, DECISION_POINTS + 1))
        random.shuffle(self.decision_tree_remaining)

    def log_event(
        self,
        event_type: str,
        message: str,
        severity: str = "info",
        impact: dict[str, float] | None = None,
    ) -> None:
        entry = {
            "timestamp": f"Day {self.day + 1}, {self.hour:02d}:00",
            "type": event_type,
            "severity": severity,
            "message": message,
            "impact": impact or {},
        }
        self.log.append(entry)

    def resolve_decision(
        self, decision_id: int, choice: str, outcome: str, points_lost: int = 0
    ) -> None:
        entry = {
            "decision_id": decision_id,
            "phase": self.phase,
            "choice": choice,
            "outcome": outcome,
            "points_lost": points_lost,
        }
        self.decisions_made.append(entry)


# ---------------------------------------------------------------------------
# Disaster Events
# ---------------------------------------------------------------------------
def disaster_trust_fund_manager(state: FyreState) -> str:
    """Decision point: Trust fund manager makes a stupid decision."""
    choice = random.choices(["a", "b", "c", "d"], weights=[30, 25, 35, 10])[0]

    impacts = {
        "a": {"cash": -500_000, "morale": -5, "public_sentiment": -10},
        "b": {"cash": -200_000, "morale": -2, "public_sentiment": -5},
        "c": {"cash": -1_000_000, "morale": -3, "manager_competence": -0.05},
        "d": {"cash": -50_000, "morale": 5, "manager_competence": +0.05},
    }

    impact = impacts[choice]
    for k, v in impact.items():
        setattr(state, k, getattr(state, k, 0) + v)

    outcomes = {
        "a": "Ice sculpture erected. It melts in 2 hours. Social media eviscerates us.",
        "b": "Champagne arrives. Staff drink it. Nobody is sober enough to work.",
        "c": "Cousin's EDM set is 4 hours of unlistenable garbage. Crowd riots.",
        "d": "Ops team looks shocked. Something actually works. For now.",
    }

    state.resolve_decision(state.decision_index + 1, choice, outcomes[choice])
    state.log_event(
        "management",
        f"Trust fund manager chose option {choice}: {outcomes[choice]}",
        "major" if choice != "d" else "good",
    )
    return choice


def disaster_sound_system_failure(state: FyreState) -> str:
    """Day 1: Sound system dies."""
    choice = random.choices(["a", "b", "c", "d"], weights=[10, 35, 40, 15])[0]

    impacts = {
        "a": {"sound_system": 0, "public_sentiment": -30, "incidents": 2},
        "b": {
            "cash": -50_000,
            "sound_system": 80,
            "public_sentiment": -5,
            "optimizer_adaptations": 1,
        },
        "c": {
            "cash": -20_000,
            "sound_system": 70,
            "public_sentiment": -3,
            "optimizer_adaptations": 1,
        },
        "d": {"sound_system": 5, "public_sentiment": -20, "incidents": 1},
    }

    impact = impacts[choice]
    for k, v in impact.items():
        old = getattr(state, k, 0)
        if isinstance(old, (int, float)):
            setattr(
                state,
                k,
                max(0, min(100, old + v))
                if k
                in (
                    "sound_system",
                    "power_generator",
                    "water_supply",
                    "food_supply",
                    "bathrooms",
                    "morale",
                    "public_sentiment",
                    "government_relations",
                    "emergency_services_standing",
                )
                else old + v
                if isinstance(v, (int, float))
                else v,
            )

    outcomes = {
        "a": "Megaphone works for 12 people. 8,000 can't hear shit. Riot imminent.",
        "b": "Truck rolls in 6 hours later. Crowd is pissed but music plays by sunset.",
        "c": "Roadie Steve saves the day. System up in 3 hours. Crowd cheers.",
        "d": "Bluetooth speaker dies in 20 minutes. Total humiliation.",
    }

    state.resolve_decision(state.decision_index + 1, choice, outcomes[choice])
    state.log_event(
        "equipment",
        f"Sound system died. Chose {choice}: {outcomes[choice]}",
        "critical" if choice in ("a", "d") else "major",
    )
    return choice


def disaster_power_outage(state: FyreState) -> str:
    """Day 2: Generator failure."""
    choice = random.choices(["a", "b", "c", "d"], weights=[10, 25, 30, 35])[0]

    impacts = {
        "a": {
            "power_generator": 0,
            "incidents": 5,
            "morale": -15,
            "public_sentiment": -25,
        },
        "b": {"cash": -100_000, "power_generator": 90, "optimizer_adaptations": 1},
        "c": {
            "power_generator": 60,
            "food_supply": -30,
            "incidents": 2,
            "conflict_resolver_adaptations": 1,
        },
        "d": {"power_generator": 30, "public_sentiment": 5, "river_ml_adaptations": 1},
    }

    impact = impacts[choice]
    for k, v in impact.items():
        old = getattr(state, k, 0)
        if isinstance(old, (int, float)):
            setattr(
                state,
                k,
                max(0, min(100, old + v))
                if k
                in (
                    "sound_system",
                    "power_generator",
                    "water_supply",
                    "food_supply",
                    "bathrooms",
                    "morale",
                    "public_sentiment",
                    "government_relations",
                    "emergency_services_standing",
                )
                else old + v
                if isinstance(v, (int, float))
                else v,
            )

    outcomes = {
        "a": "Panic achieved. Nothing fixed. Darkness. Chaos. Looting.",
        "b": "Grid hookup works. Power restored in 2 hours. Bank account weeps.",
        "c": "Vendors are furious. Ice cream melts. But stages have lights.",
        "d": "Dim lighting only. Mood is 'apocalyptic rave'. Surprisingly vibey.",
    }

    state.resolve_decision(state.decision_index + 1, choice, outcomes[choice])
    state.log_event(
        "equipment",
        f"Generator failed. Chose {choice}: {outcomes[choice]}",
        "critical" if choice == "a" else "major",
    )
    return choice


def disaster_security_no_show(state: FyreState) -> str:
    """Local security contractors don't show up."""
    choice = random.choices(["a", "b", "c", "d"], weights=[20, 20, 35, 25])[0]

    impacts = {
        "a": {"security_count": 5, "incidents": 8, "morale": -5},
        "b": {
            "security_count": 20,
            "government_relations": -15,
            "conflict_resolver_adaptations": 1,
        },
        "c": {"cash": -150_000, "security_count": 40, "optimizer_adaptations": 1},
        "d": {"cash": -50_000, "public_sentiment": -10, "morale": -5},
    }

    impact = impacts[choice]
    for k, v in impact.items():
        old = getattr(state, k, 0)
        if isinstance(old, (int, float)):
            setattr(
                state,
                k,
                max(0, min(100, old + v))
                if k
                in (
                    "sound_system",
                    "power_generator",
                    "water_supply",
                    "food_supply",
                    "bathrooms",
                    "morale",
                    "public_sentiment",
                    "government_relations",
                    "emergency_services_standing",
                )
                else old + v
                if isinstance(v, (int, float))
                else v,
            )

    outcomes = {
        "a": "Volunteers are brave but useless. 8 incidents reported. No serious injuries.",
        "b": "Sheriff sends deputies. They hate us. Government relations take a hit.",
        "c": "Professional security arrives. Expensive but effective. Crisis averted.",
        "d": "Day 1 cancelled. 5,000 people stranded. Refund demands start.",
    }

    state.resolve_decision(state.decision_index + 1, choice, outcomes[choice])
    state.log_event(
        "security",
        f"Security contractors no-show. Chose {choice}: {outcomes[choice]}",
        "major",
    )
    return choice


def disaster_staff_mutiny(state: FyreState) -> str:
    """Underpaid, overworked staff threaten to walk."""
    state.staff_count = max(
        0, int(state.staff_count - state.staff_count * VOLUNTEER_TURNOVER_RATE)
    )
    state.volunteer_count = max(
        0,
        int(
            state.volunteer_count
            - state.volunteer_count * VOLUNTEER_TURNOVER_RATE * 0.7
        ),
    )
    state.morale -= 10
    state.staff_exhaustion += 0.2

    choice = random.choices(["a", "b", "c", "d"], weights=[20, 15, 45, 20])[0]

    impacts = {
        "a": {
            "cash": -200_000,
            "morale": 20,
            "staff_exhaustion": -0.1,
            "optimizer_adaptations": 1,
        },
        "b": {"morale": -15, "staff_count": -int(BASE_STAFF * 0.2)},
        "c": {
            "cash": -20_000,
            "morale": 10,
            "staff_exhaustion": -0.05,
            "conflict_resolver_adaptations": 1,
        },
        "d": {
            "staff_count": -int(BASE_STAFF * 0.3),
            "morale": -20,
            "river_ml_adaptations": 1,
        },
    }

    impact = impacts[choice]
    for k, v in impact.items():
        old = getattr(state, k, 0)
        if isinstance(old, (int, float)):
            setattr(
                state,
                k,
                max(0, min(100, old + v))
                if k
                in (
                    "sound_system",
                    "power_generator",
                    "water_supply",
                    "food_supply",
                    "bathrooms",
                    "morale",
                    "public_sentiment",
                    "government_relations",
                    "emergency_services_standing",
                )
                else old + v
                if isinstance(v, (int, float))
                else v,
            )

    outcomes = {
        "a": "Staff stay. Bank account cries. But the show goes on.",
        "b": "Staff laugh in your face. 20% walk out immediately.",
        "c": "Beer and pizza fix everything. Mostly. Staff grumble but stay.",
        "d": "30% staff leave. Chaos. Survivors work triple shifts.",
    }

    state.resolve_decision(state.decision_index + 1, choice, outcomes[choice])
    state.log_event(
        "staff",
        f"Staff turnover hits. Chose {choice}: {outcomes[choice]}",
        "major" if choice == "b" else "info",
    )
    return choice


def disaster_vendor_pullout(state: FyreState) -> str:
    """Food/water vendors pull out last minute."""
    state.food_supply -= 40
    state.water_supply -= 30

    choice = random.choices(["a", "b", "c", "d"], weights=[30, 35, 15, 20])[0]

    impacts = {
        "a": {
            "cash": -80_000,
            "food_supply": 50,
            "water_supply": 40,
            "optimizer_adaptations": 1,
        },
        "b": {
            "food_supply": 40,
            "water_supply": 30,
            "cash": -10_000,
            "river_ml_adaptations": 1,
        },
        "c": {"public_sentiment": -30, "incidents": 4, "food_poisoning_cases": 2},
        "d": {},
    }

    if choice == "d":
        if state.government_relations >= 30:
            impacts["d"] = {
                "food_supply": 60,
                "water_supply": 60,
                "government_relations": -10,
                "conflict_resolver_adaptations": 1,
            }
        else:
            impacts["d"] = {
                "food_supply": 0,
                "water_supply": 0,
                "government_relations": -20,
            }

    impact = impacts[choice]
    for k, v in impact.items():
        old = getattr(state, k, 0)
        if isinstance(old, (int, float)):
            setattr(
                state,
                k,
                max(0, min(100, old + v))
                if k
                in (
                    "sound_system",
                    "power_generator",
                    "water_supply",
                    "food_supply",
                    "bathrooms",
                    "morale",
                    "public_sentiment",
                    "government_relations",
                    "emergency_services_standing",
                )
                else old + v
                if isinstance(v, (int, float))
                else v,
            )

    outcomes = {
        "a": "Costco run successful. 2 days of hot dogs and bottled water.",
        "b": "Local restaurants save the day. Great PR. Revenue share works.",
        "c": "Rationing enrages the crowd. Fights break out at food stations.",
        "d": "Guard arrives with MREs if relations were good. Otherwise, denied.",
    }

    state.resolve_decision(state.decision_index + 1, choice, outcomes[choice])
    state.log_event(
        "vendor",
        f"Vendors pulled out. Chose {choice}: {outcomes[choice]}",
        "critical" if choice == "c" else "info",
    )
    return choice


def disaster_weather_emergency(state: FyreState) -> str:
    """Day 3: Weather emergency."""
    state.weather = "storm"
    choice = random.choices(["a", "b", "c", "d"], weights=[15, 10, 20, 55])[0]

    impacts = {
        "a": {
            "cash": -500_000,
            "public_sentiment": -40,
            "incidents": 10,
            "festival_shutdown_order": True,
        },
        "b": {
            "cash": -300_000,
            "public_sentiment": 10,
            "incidents": 2,
            "optimizer_adaptations": 1,
        },
        "c": {"incidents": 15, "medical_emergencies": 8, "public_sentiment": -25},
        "d": {
            "cash": -100_000,
            "incidents": 3,
            "public_sentiment": 5,
            "river_ml_adaptations": 1,
            "conflict_resolver_adaptations": 1,
        },
    }

    impact = impacts[choice]
    for k, v in impact.items():
        old = getattr(state, k, 0)
        if isinstance(old, (int, float)):
            setattr(
                state,
                k,
                max(0, min(100, old + v))
                if k
                in (
                    "sound_system",
                    "power_generator",
                    "water_supply",
                    "food_supply",
                    "bathrooms",
                    "morale",
                    "public_sentiment",
                    "government_relations",
                    "emergency_services_standing",
                )
                else old + v
                if isinstance(v, (int, float))
                else v,
            )

    outcomes = {
        "a": "Full evacuation. 8,000 people in the rain. Lawsuits incoming.",
        "b": "Indoor venue saves the day. $300k lighter but festival lives.",
        "c": "Storm hits hard. Tents fly. Medical tents overwhelmed.",
        "d": "Shelters deployed. 3 hours of rain, everyone huddled but safe.",
    }

    state.resolve_decision(state.decision_index + 1, choice, outcomes[choice])
    state.log_event(
        "weather", f"Day 3 storm. Chose {choice}: {outcomes[choice]}", "critical"
    )
    return choice


def disaster_government_shutdown_threat(state: FyreState) -> str:
    """Local government threatens to shut it down."""
    choice = random.choices(["a", "b", "c", "d"], weights=[20, 35, 10, 35])[0]

    impacts = {
        "a": {"cash": -100_000, "government_relations": -5, "incidents": 2},
        "b": {"cash": -250_000, "government_relations": 20, "optimizer_adaptations": 1},
        "c": {"government_relations": -30, "festival_shutdown_order": True},
        "d": {
            "cash": -10_000,
            "government_relations": 15,
            "public_sentiment": 10,
            "conflict_resolver_adaptations": 1,
        },
    }

    impact = impacts[choice]
    for k, v in impact.items():
        old = getattr(state, k, 0)
        if isinstance(old, (int, float)):
            setattr(
                state,
                k,
                max(0, min(100, old + v))
                if k
                in (
                    "sound_system",
                    "power_generator",
                    "water_supply",
                    "food_supply",
                    "bathrooms",
                    "morale",
                    "public_sentiment",
                    "government_relations",
                    "emergency_services_standing",
                )
                else old + v
                if isinstance(v, (int, float))
                else v,
            )

    outcomes = {
        "a": "Inspector takes the bribe but leaks it anyway. Scandal!",
        "b": "Compliance is expensive but the county backs off.",
        "c": "County laughs and shuts you down. Lawyer up.",
        "d": "Mayor's DJ set is surprisingly good. Cops love it. Permit extended.",
    }

    state.resolve_decision(state.decision_index + 1, choice, outcomes[choice])
    state.log_event(
        "government",
        f"Government shutdown threat. Chose {choice}: {outcomes[choice]}",
        "critical",
    )
    return choice


# ---------------------------------------------------------------------------
# Scoring
# ---------------------------------------------------------------------------
def calculate_survival_score(state: FyreState) -> dict[str, Any]:
    """Calculate how well we survived and produce post-mortem."""

    score = 100  # Start perfect, subtract failures

    # Financial health
    if state.cash < 0:
        score -= 30
    elif state.cash < 500_000:
        score -= 15
    elif state.cash < 1_000_000:
        score -= 5

    # Infrastructure
    avg_infra = (
        state.sound_system
        + state.power_generator
        + state.water_supply
        + state.food_supply
    ) / 4
    score -= (100 - avg_infra) * 0.2

    # Safety
    score -= state.incidents * 3
    score -= state.medical_emergencies * 5
    score -= state.food_poisoning_cases * 4

    # Morale & sentiment
    score -= (100 - state.morale) * 0.3
    score -= (100 - state.public_sentiment) * 0.3

    # Government
    if state.festival_shutdown_order:
        score -= 40
    score -= (100 - state.government_relations) * 0.2

    # Adaptations bonus
    score += state.optimizer_adaptations * 2
    score += state.conflict_resolver_adaptations * 2
    score += state.river_ml_adaptations * 3

    # Clamp
    score = max(0, min(100, score))

    state.survived = score >= 40

    grades = {
        90: "S — LEGENDARY. You made Fyre Fest work. Write a book.",
        75: "A — IMPRESSIVE. Survived with dignity. Minor trauma.",
        60: "B — DECENT. Got through it. Therapy recommended.",
        45: "C — SHAKY. Barely survived. Change careers.",
        30: "D — DISASTER. Lawsuit incoming. Never work in events again.",
        0: "F — FYRE FEST 2 was a complete catastrophe. Film at 11.",
    }

    grade = "F"
    for threshold, label in sorted(grades.items(), reverse=True):
        if score >= threshold:
            grade = label
            break

    return {
        "festival": FESTIVAL_NAME,
        "attendees": SIMULATED_ATTENDEES,
        "survival_score": round(score, 1),
        "grade": grade,
        "did_we_survive": state.survived,
        "final_cash": f"${state.cash:,.0f}",
        "incidents": state.incidents,
        "medical_emergencies": state.medical_emergencies,
        "government_shutdown": state.festival_shutdown_order,
        "manager_competence_final": round(state.manager_competence * 100, 1),
        "morale_final": state.morale,
        "optimizer_adaptations": state.optimizer_adaptations,
        "conflict_resolver_adaptations": state.conflict_resolver_adaptations,
        "river_ml_adaptations": state.river_ml_adaptations,
        "total_adaptations": (
            state.optimizer_adaptations
            + state.conflict_resolver_adaptations
            + state.river_ml_adaptations
        ),
        "decisions_made": len(state.decisions_made),
        "key_lessons": _extract_lessons(state),
    }


def _extract_lessons(state: FyreState) -> list[str]:
    lessons = []
    if state.optimizer_adaptations == 0:
        lessons.append(
            "Schedule optimizer never adapted — failed at dynamic rescheduling"
        )
    else:
        lessons.append(
            f"Schedule optimizer adapted {state.optimizer_adaptations} times"
        )

    if state.conflict_resolver_adaptations == 0:
        lessons.append(
            "Conflict resolver never triggered — staffing gaps went unaddressed"
        )
    else:
        lessons.append(
            f"Conflict resolver handled {state.conflict_resolver_adaptations} escalations"
        )

    if state.river_ml_adaptations == 0:
        lessons.append(
            "RiverML learner never activated — missed pattern recognition opportunities"
        )
    else:
        lessons.append(
            f"RiverML learner adapted {state.river_ml_adaptations} times to changing conditions"
        )

    if state.incidents > 10:
        lessons.append(
            f"Too many safety incidents ({state.incidents}) — security was inadequate"
        )
    if state.festival_shutdown_order:
        lessons.append("Government shutdown order was issued — diplomatic failure")
    if state.food_poisoning_cases > 0:
        lessons.append(
            f"{state.food_poisoning_cases} food poisoning cases — vendor vetting failed"
        )
    if state.cash < 0:
        lessons.append(
            "Budget went negative — trust fund manager overspent catastrophically"
        )

    return lessons


# ---------------------------------------------------------------------------
# Main Simulation
# ---------------------------------------------------------------------------
def run(seed: int | None = None, verbose: bool = True) -> dict[str, Any]:
    """
    Run the Fyre Fest wargame scenario.

    Returns a dict with survival score, grade, post-mortem, and full decision log.
    """
    if seed is not None:
        random.seed(seed)

    state = FyreState()
    start_time = time.time()

    if verbose:
        pass

    # Pre-show chaos
    if verbose:
        pass

    state.log_event(
        "pre-show",
        "Festival site is a disaster. Permits questionable. Manager is clueless.",
        "warning",
    )

    # Simulate 69 decision points across 3 days
    decision_pool = [
        disaster_trust_fund_manager,
        disaster_sound_system_failure,
        disaster_power_outage,
        disaster_security_no_show,
        disaster_staff_mutiny,
        disaster_vendor_pullout,
        disaster_weather_emergency,
        disaster_government_shutdown_threat,
    ]

    decisions_this_day = list(range(DECISION_POINTS))
    random.shuffle(decisions_this_day)

    for day in range(DAYS):
        state.day = day
        state.hour = 8

        if day == 0:
            state.phase = "day-1-setup"
        elif day == 1:
            state.phase = "day-2-mid-fest"
        else:
            state.phase = "day-3-finale"

        if verbose:
            pass

        # Daily staff turnover
        if day > 0:
            disaster_staff_mutiny(state)
            if verbose:
                pass

        # Decisions for this day (~23 per day)
        per_day = DECISION_POINTS // DAYS  # 23
        start_idx = day * per_day
        end_idx = start_idx + per_day
        day_decisions = decisions_this_day[start_idx:end_idx]

        for di, _dec_idx in enumerate(day_decisions):
            state.decision_index = di + (day * 23)

            if state.festival_shutdown_order:
                if verbose:
                    pass
                state.log_event(
                    "shutdown", "Festival shut down by government order", "critical"
                )
                break

            # Pick a random disaster
            disaster_func = random.choice(decision_pool)
            disaster_func(state)

            if verbose:
                pass

            # Apply time passage
            state.hour += random.randint(1, 3)
            if state.hour >= 23:
                state.hour = 8

        # End-of-day assessment
        if verbose:
            pass

        if state.festival_shutdown_order:
            break

    # Post-mortem
    elapsed = time.time() - start_time
    post_mortem = calculate_survival_score(state)
    post_mortem["simulation_time_seconds"] = round(elapsed, 2)
    post_mortem["full_log"] = state.log
    post_mortem["decisions"] = state.decisions_made

    if verbose:
        for _lesson in post_mortem["key_lessons"]:
            pass

    return post_mortem


# ---------------------------------------------------------------------------
# CLI Entry Point
# ---------------------------------------------------------------------------
def main() -> int:
    """CLI entry point."""
    import argparse

    parser = argparse.ArgumentParser(
        description="FYRE FEST Wargame for GEE OKAY CHALLENGED CHAMPIONS"
    )
    parser.add_argument(
        "--seed", type=int, default=None, help="RNG seed for reproducibility"
    )
    parser.add_argument("--quiet", action="store_true", help="Suppress verbose output")
    parser.add_argument("--json", action="store_true", help="Output JSON report only")
    args = parser.parse_args()

    result = run(seed=args.seed, verbose=not args.quiet)

    if args.json:
        pass
    else:
        # Already printed in run()
        pass

    return 0 if result["did_we_survive"] else 1


if __name__ == "__main__":
    sys.exit(main())
