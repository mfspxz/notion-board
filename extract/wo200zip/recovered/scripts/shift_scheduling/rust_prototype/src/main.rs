//! GEE OKAY CHALLENGED CHAMPIONS — Shift Scheduling Server
//!
//! Local-first, single-binary scheduling tool. actix-web + rusqlite.
//! Bind: 127.0.0.1:8080 (loopback only — single-operator tool).
//!
//! Run:
//!   cargo run
//!   # → http://127.0.0.1:8080

use actix_web::{web, App, HttpServer, HttpResponse};
use rusqlite::Connection;
use serde::{Deserialize, Serialize};
use std::path::Path;
use std::sync::Mutex;
use uuid::Uuid;
use chrono::Utc;

mod scheduler;

// ======================================================================
// App State
// ======================================================================
struct AppState {
    db: Mutex<Connection>,
}

/// Helper: lock DB, return connection or 503 error.
fn lock_db(data: &web::Data<AppState>) -> Result<std::sync::MutexGuard<'_, Connection>, HttpResponse> {
    data.db.lock().map_err(|_| {
        HttpResponse::ServiceUnavailable().json(serde_json::json!({"error":"database lock poisoned — restart server"}))
    })
}

// ======================================================================
// DB Init
// ======================================================================
fn init_db(db_path: &str) -> Connection {
    let conn = Connection::open(db_path)
        .expect("Failed to open SQLite database");

    // Enable foreign key enforcement and WAL mode for durability
    conn.execute_batch("PRAGMA foreign_keys = ON; PRAGMA journal_mode = WAL;").unwrap();

    conn.execute_batch("
        CREATE TABLE IF NOT EXISTS shift_event (
            event_uuid TEXT PRIMARY KEY,
            event_name TEXT NOT NULL DEFAULT 'New Event',
            event_type TEXT NOT NULL DEFAULT 'conference',
            description TEXT NOT NULL DEFAULT '',
            timezone TEXT NOT NULL DEFAULT 'UTC',
            start_time TEXT NOT NULL DEFAULT '',
            end_time TEXT NOT NULL DEFAULT '',
            status TEXT NOT NULL DEFAULT 'draft',
            roles_required TEXT NOT NULL DEFAULT '{}',
            schedule_metadata TEXT NOT NULL DEFAULT '{}',
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS shift_agent (
            agent_uuid TEXT PRIMARY KEY,
            event_uuid TEXT NOT NULL,
            name TEXT NOT NULL DEFAULT 'Unnamed',
            email TEXT NOT NULL DEFAULT '',
            phone TEXT NOT NULL DEFAULT '',
            roles TEXT NOT NULL DEFAULT '[]',
            max_hours_per_shift INTEGER NOT NULL DEFAULT 8,
            max_hours_total INTEGER NOT NULL DEFAULT 40,
            preferences TEXT NOT NULL DEFAULT '{}',
            skills TEXT NOT NULL DEFAULT '[]',
            is_active INTEGER NOT NULL DEFAULT 1,
            FOREIGN KEY (event_uuid) REFERENCES shift_event(event_uuid) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS shift_availability (
            avail_uuid TEXT PRIMARY KEY,
            agent_uuid TEXT NOT NULL,
            event_uuid TEXT NOT NULL,
            window_start TEXT NOT NULL,
            window_end TEXT NOT NULL,
            is_preferred INTEGER NOT NULL DEFAULT 0,
            unavailable_windows TEXT NOT NULL DEFAULT '[]',
            notes TEXT NOT NULL DEFAULT '',
            FOREIGN KEY (agent_uuid) REFERENCES shift_agent(agent_uuid) ON DELETE CASCADE,
            FOREIGN KEY (event_uuid) REFERENCES shift_event(event_uuid) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS shift_assignment (
            shift_uuid TEXT PRIMARY KEY,
            event_uuid TEXT NOT NULL,
            agent_uuid TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT '',
            zone TEXT NOT NULL DEFAULT 'main',
            shift_start TEXT NOT NULL,
            shift_end TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'scheduled',
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            FOREIGN KEY (event_uuid) REFERENCES shift_event(event_uuid) ON DELETE CASCADE,
            FOREIGN KEY (agent_uuid) REFERENCES shift_agent(agent_uuid) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS audit_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            table_name TEXT NOT NULL,
            record_uuid TEXT NOT NULL,
            action TEXT NOT NULL,
            old_values TEXT DEFAULT '',
            new_values TEXT DEFAULT ''
        );
    ").expect("Failed to create tables");

    println!("  DB: {} (SQLite, FK=ON)", db_path);
    conn
}

fn audit(conn: &Connection, table: &str, uuid: &str, action: &str, old: &str, new: &str) {
    let now = Utc::now().to_rfc3339();
    let _ = conn.execute(
        "INSERT INTO audit_log (timestamp, table_name, record_uuid, action, old_values, new_values)
         VALUES (?1, ?2, ?3, ?4, ?5, ?6)",
        rusqlite::params![now, table, uuid, action, old, new],
    );
}

// ======================================================================
// Models
// ======================================================================
#[derive(Debug, Serialize, Deserialize)]
struct HealthResponse {
    status: String,
    db: String,
    version: String,
}

#[derive(Debug, Serialize, Deserialize)]
struct Event {
    event_uuid: String,
    event_name: String,
    event_type: String,
    description: String,
    timezone: String,
    start_time: String,
    end_time: String,
    status: String,
    roles_required: String,
    schedule_metadata: String,
    created_at: String,
    updated_at: String,
}

#[derive(Debug, Serialize, Deserialize)]
struct CreateEventRequest {
    #[serde(default = "default_event_name")]
    event_name: String,
    #[serde(default = "default_event_type")]
    event_type: String,
    #[serde(default)]
    description: String,
    #[serde(default = "default_timezone")]
    timezone: String,
    #[serde(default)]
    start_time: String,
    #[serde(default)]
    end_time: String,
    #[serde(default = "default_status")]
    status: String,
    #[serde(default)]
    roles_required: Option<serde_json::Value>,
    #[serde(default)]
    schedule_metadata: Option<serde_json::Value>,
}

fn default_event_name() -> String { "New Event".to_string() }
fn default_event_type() -> String { "conference".to_string() }
fn default_timezone() -> String { "UTC".to_string() }
fn default_status() -> String { "draft".to_string() }

#[derive(Debug, Serialize, Deserialize, Clone)]
struct Agent {
    agent_uuid: String,
    event_uuid: String,
    name: String,
    email: String,
    phone: String,
    roles: String,
    max_hours_per_shift: i32,
    max_hours_total: i32,
    preferences: String,
    skills: String,
    is_active: i32,
}

#[derive(Debug, Serialize, Deserialize)]
struct CreateAgentRequest {
    #[serde(default = "default_agent_name")]
    name: String,
    #[serde(default)]
    email: String,
    #[serde(default)]
    phone: String,
    #[serde(default)]
    roles: Option<Vec<String>>,
    #[serde(default = "default_max_per_shift")]
    max_hours_per_shift: i32,
    #[serde(default = "default_max_total")]
    max_hours_total: i32,
    #[serde(default)]
    preferences: Option<serde_json::Value>,
    #[serde(default)]
    skills: Option<Vec<String>>,
    #[serde(default = "default_active")]
    is_active: i32,
}

fn default_agent_name() -> String { "Unnamed".to_string() }
fn default_max_per_shift() -> i32 { 8 }
fn default_max_total() -> i32 { 40 }
fn default_active() -> i32 { 1 }

#[derive(Debug, Serialize, Deserialize)]
struct ShiftAssignment {
    shift_uuid: String,
    event_uuid: String,
    agent_uuid: String,
    role: String,
    zone: String,
    shift_start: String,
    shift_end: String,
    status: String,
    created_at: String,
    updated_at: String,
    #[serde(default)]
    agent_name: Option<String>,
    #[serde(default)]
    event_name: Option<String>,
}

#[derive(Debug, Serialize, Deserialize)]
struct CreateShiftRequest {
    agent_uuid: String,
    role: String,
    #[serde(default = "default_zone")]
    zone: String,
    shift_start: String,
    shift_end: String,
    #[serde(default = "default_shift_status")]
    status: String,
}

fn default_zone() -> String { "main".to_string() }
fn default_shift_status() -> String { "scheduled".to_string() }

#[derive(Debug, Serialize, Deserialize)]
struct Conflict {
    #[serde(rename = "type")]
    conflict_type: String,
    severity: String,
    #[serde(default)]
    agent_name: Option<String>,
    #[serde(default)]
    agent_uuid: Option<String>,
    #[serde(default)]
    shift_uuid: Option<String>,
    #[serde(default)]
    shift_start: Option<String>,
    #[serde(default)]
    shift_end: Option<String>,
    #[serde(default)]
    role: Option<String>,
    #[serde(default)]
    needed: Option<i32>,
    #[serde(default)]
    assigned: Option<i32>,
    #[serde(default)]
    total_hours: Option<f64>,
    #[serde(default)]
    max_hours: Option<i32>,
    message: String,
}

#[derive(Debug, Serialize, Deserialize)]
struct ConflictResponse {
    event_uuid: String,
    conflicts: Vec<Conflict>,
    count: usize,
}

#[derive(Debug, Serialize, Deserialize)]
struct StatusResponse {
    status: String,
}

#[derive(Debug, Serialize, Deserialize)]
struct OptimizeResponse {
    event_uuid: String,
    original_conflicts: usize,
    remaining_conflicts: usize,
    adaptations: Vec<String>,
}

// ======================================================================
// Routes
// ======================================================================

/// GET /api/health
async fn health(data: web::Data<AppState>) -> HttpResponse {
    let db_status = match data.db.lock() {
        Ok(_) => "sqlite",
        Err(_) => "error",
    };
    HttpResponse::Ok().json(HealthResponse {
        status: "ok".to_string(),
        db: db_status.to_string(),
        version: "0.2.0".to_string(),
    })
}

/// GET /api/events
async fn list_events(data: web::Data<AppState>) -> HttpResponse {
    let conn = match lock_db(&data) { Ok(c) => c, Err(e) => return e };
    let mut stmt = match conn.prepare(
        "SELECT event_uuid, event_name, event_type, description, timezone,
                start_time, end_time, status, roles_required, schedule_metadata,
                created_at, updated_at
         FROM shift_event ORDER BY created_at DESC"
    ) {
        Ok(s) => s,
        Err(e) => return HttpResponse::InternalServerError().json(
            serde_json::json!({"error": format!("prepare: {e}")}))
    };
    let events: Vec<Event> = match stmt.query_map([], |row| {
        Ok(Event {
            event_uuid: row.get(0)?, event_name: row.get(1)?, event_type: row.get(2)?,
            description: row.get(3)?, timezone: row.get(4)?, start_time: row.get(5)?,
            end_time: row.get(6)?, status: row.get(7)?, roles_required: row.get(8)?,
            schedule_metadata: row.get(9)?, created_at: row.get(10)?, updated_at: row.get(11)?,
        })
    }) {
        Ok(rows) => rows.filter_map(|r| r.ok()).collect(),
        Err(e) => return HttpResponse::InternalServerError().json(
            serde_json::json!({"error": format!("query: {e}")}))
    };
    HttpResponse::Ok().json(events)
}

/// POST /api/events
async fn create_event(data: web::Data<AppState>, body: web::Json<CreateEventRequest>) -> HttpResponse {
    let conn = match lock_db(&data) { Ok(c) => c, Err(e) => return e };
    let uid = Uuid::new_v4().to_string();
    let now = Utc::now().to_rfc3339();
    let roles_json = body.roles_required.as_ref().map(|v| v.to_string()).unwrap_or_else(|| "{}".into());
    let meta_json = body.schedule_metadata.as_ref().map(|v| v.to_string()).unwrap_or_else(|| "{}".into());

    if let Err(e) = conn.execute(
        "INSERT INTO shift_event (event_uuid, event_name, event_type, description, timezone,
         start_time, end_time, status, roles_required, schedule_metadata, created_at, updated_at)
         VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11, ?12)",
        rusqlite::params![uid, body.event_name, body.event_type, body.description,
            body.timezone, body.start_time, body.end_time, body.status, roles_json, meta_json, now, now],
    ) { return HttpResponse::InternalServerError().json(serde_json::json!({"error": format!("insert: {e}")})); }

    match conn.query_row(
        "SELECT event_uuid, event_name, event_type, description, timezone,
                start_time, end_time, status, roles_required, schedule_metadata,
                created_at, updated_at FROM shift_event WHERE event_uuid=?1", [&uid],
        |row| Ok(Event {
            event_uuid: row.get(0)?, event_name: row.get(1)?, event_type: row.get(2)?,
            description: row.get(3)?, timezone: row.get(4)?, start_time: row.get(5)?,
            end_time: row.get(6)?, status: row.get(7)?, roles_required: row.get(8)?,
            schedule_metadata: row.get(9)?, created_at: row.get(10)?, updated_at: row.get(11)?,
        })
    ) {
        Ok(row) => HttpResponse::Created().json(row),
        Err(e) => HttpResponse::InternalServerError().json(serde_json::json!({"error": format!("readback: {e}")})),
    }
}

/// GET /api/events/{event_uuid}
async fn get_event(data: web::Data<AppState>, path: web::Path<String>) -> HttpResponse {
    let event_uuid = path.into_inner();
    let conn = match lock_db(&data) { Ok(c) => c, Err(e) => return e };
    match conn.query_row(
        "SELECT event_uuid, event_name, event_type, description, timezone,
                start_time, end_time, status, roles_required, schedule_metadata,
                created_at, updated_at FROM shift_event WHERE event_uuid=?1", [&event_uuid],
        |row| Ok(Event {
            event_uuid: row.get(0)?, event_name: row.get(1)?, event_type: row.get(2)?,
            description: row.get(3)?, timezone: row.get(4)?, start_time: row.get(5)?,
            end_time: row.get(6)?, status: row.get(7)?, roles_required: row.get(8)?,
            schedule_metadata: row.get(9)?, created_at: row.get(10)?, updated_at: row.get(11)?,
        })
    ) {
        Ok(event) => HttpResponse::Ok().json(event),
        Err(_) => HttpResponse::NotFound().json(serde_json::json!({"error": "not found"})),
    }
}

/// PUT /api/events/{event_uuid}
async fn update_event(data: web::Data<AppState>, path: web::Path<String>, body: web::Json<serde_json::Value>) -> HttpResponse {
    let event_uuid = path.into_inner();
    let conn = match lock_db(&data) { Ok(c) => c, Err(e) => return e };
    let now = Utc::now().to_rfc3339();
    let b = body.into_inner();
    let mut fields: Vec<String> = Vec::new();
    let mut params: Vec<Box<dyn rusqlite::types::ToSql>> = Vec::new();

    for key in &["event_name", "event_type", "description", "timezone", "start_time", "end_time", "status"] {
        if let Some(val) = b.get(key).and_then(|v| v.as_str()) {
            fields.push(format!("{} = ?", key));
            params.push(Box::new(val.to_string()));
        }
    }
    for key in &["roles_required", "schedule_metadata"] {
        if let Some(val) = b.get(key) {
            fields.push(format!("{} = ?", key));
            params.push(Box::new(val.to_string()));
        }
    }
    if fields.is_empty() { return HttpResponse::BadRequest().json(serde_json::json!({"error": "no fields"})); }
    fields.push("updated_at = ?".to_string());
    params.push(Box::new(now));
    params.push(Box::new(event_uuid.clone()));
    let sql = format!("UPDATE shift_event SET {} WHERE event_uuid = ?", fields.join(", "));
    let param_refs: Vec<&dyn rusqlite::types::ToSql> = params.iter().map(|p| p.as_ref()).collect();
    if let Err(e) = conn.execute(&sql, param_refs.as_slice()) {
        return HttpResponse::InternalServerError().json(serde_json::json!({"error": format!("update: {e}")}));
    }
    match conn.query_row(
        "SELECT event_uuid, event_name, event_type, description, timezone,
                start_time, end_time, status, roles_required, schedule_metadata,
                created_at, updated_at FROM shift_event WHERE event_uuid=?1", [&event_uuid],
        |row| Ok(Event {
            event_uuid: row.get(0)?, event_name: row.get(1)?, event_type: row.get(2)?,
            description: row.get(3)?, timezone: row.get(4)?, start_time: row.get(5)?,
            end_time: row.get(6)?, status: row.get(7)?, roles_required: row.get(8)?,
            schedule_metadata: row.get(9)?, created_at: row.get(10)?, updated_at: row.get(11)?,
        })
    ) {
        Ok(row) => HttpResponse::Ok().json(row),
        Err(e) => HttpResponse::InternalServerError().json(serde_json::json!({"error": format!("readback: {e}")})),
    }
}

/// DELETE /api/events/{event_uuid} — cascades via ON DELETE CASCADE
async fn delete_event(data: web::Data<AppState>, path: web::Path<String>) -> HttpResponse {
    let event_uuid = path.into_inner();
    let conn = match lock_db(&data) { Ok(c) => c, Err(e) => return e };
    audit(&conn, "shift_event", &event_uuid, "DELETE", "", "");
    if let Err(e) = conn.execute("DELETE FROM shift_event WHERE event_uuid=?1", [&event_uuid]) {
        return HttpResponse::InternalServerError().json(serde_json::json!({"error": format!("delete: {e}")}));
    }
    HttpResponse::Ok().json(StatusResponse { status: "deleted".to_string() })
}

/// GET /api/events/{event_uuid}/agents
async fn list_agents(data: web::Data<AppState>, path: web::Path<String>) -> HttpResponse {
    let event_uuid = path.into_inner();
    let conn = match lock_db(&data) { Ok(c) => c, Err(e) => return e };
    let mut stmt = match conn.prepare(
        "SELECT agent_uuid, event_uuid, name, email, phone, roles,
                max_hours_per_shift, max_hours_total, preferences, skills, is_active
         FROM shift_agent WHERE event_uuid=?1 ORDER BY name"
    ) { Ok(s) => s, Err(e) => return HttpResponse::InternalServerError().json(serde_json::json!({"error": format!("prepare: {e}")})) };
    let agents: Vec<Agent> = stmt.query_map([&event_uuid], |row| Ok(Agent {
        agent_uuid: row.get(0)?, event_uuid: row.get(1)?, name: row.get(2)?,
        email: row.get(3)?, phone: row.get(4)?, roles: row.get(5)?,
        max_hours_per_shift: row.get(6)?, max_hours_total: row.get(7)?,
        preferences: row.get(8)?, skills: row.get(9)?, is_active: row.get(10)?,
    })).unwrap_or_else(|_| panic!()).filter_map(|r| r.ok()).collect();
    HttpResponse::Ok().json(agents)
}

/// POST /api/events/{event_uuid}/agents
async fn create_agent(data: web::Data<AppState>, path: web::Path<String>, body: web::Json<CreateAgentRequest>) -> HttpResponse {
    let event_uuid = path.into_inner();
    let conn = match lock_db(&data) { Ok(c) => c, Err(e) => return e };
    let uid = Uuid::new_v4().to_string();
    let roles_json = body.roles.as_ref().map(|v| serde_json::to_string(v).unwrap_or_else(|_| "[]".into())).unwrap_or_else(|| "[]".into());
    let prefs_json = body.preferences.as_ref().map(|v| v.to_string()).unwrap_or_else(|| "{}".into());
    let skills_json = body.skills.as_ref().map(|v| serde_json::to_string(v).unwrap_or_else(|_| "[]".into())).unwrap_or_else(|| "[]".into());

    if let Err(e) = conn.execute(
        "INSERT INTO shift_agent (agent_uuid, event_uuid, name, email, phone, roles,
         max_hours_per_shift, max_hours_total, preferences, skills, is_active)
         VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11)",
        rusqlite::params![uid, event_uuid, body.name, body.email, body.phone,
            roles_json, body.max_hours_per_shift, body.max_hours_total, prefs_json, skills_json, body.is_active],
    ) { return HttpResponse::InternalServerError().json(serde_json::json!({"error": format!("insert: {e}")})); }

    audit(&conn, "shift_agent", &uid, "CREATE", "", &body.name);

    match conn.query_row(
        "SELECT agent_uuid, event_uuid, name, email, phone, roles,
                max_hours_per_shift, max_hours_total, preferences, skills, is_active
         FROM shift_agent WHERE agent_uuid=?1", [&uid],
        |row| Ok(Agent {
            agent_uuid: row.get(0)?, event_uuid: row.get(1)?, name: row.get(2)?,
            email: row.get(3)?, phone: row.get(4)?, roles: row.get(5)?,
            max_hours_per_shift: row.get(6)?, max_hours_total: row.get(7)?,
            preferences: row.get(8)?, skills: row.get(9)?, is_active: row.get(10)?,
        })
    ) {
        Ok(row) => HttpResponse::Created().json(row),
        Err(e) => HttpResponse::InternalServerError().json(serde_json::json!({"error": format!("readback: {e}")})),
    }
}

/// GET /api/events/{event_uuid}/shifts
async fn list_shifts(data: web::Data<AppState>, path: web::Path<String>) -> HttpResponse {
    let event_uuid = path.into_inner();
    let conn = match lock_db(&data) { Ok(c) => c, Err(e) => return e };
    let mut stmt = match conn.prepare(
        "SELECT sa.shift_uuid, sa.event_uuid, sa.agent_uuid, sa.role, sa.zone,
                sa.shift_start, sa.shift_end, sa.status, sa.created_at, sa.updated_at,
                a.name as agent_name, e.event_name as event_name
         FROM shift_assignment sa
         LEFT JOIN shift_agent a ON sa.agent_uuid = a.agent_uuid
         LEFT JOIN shift_event e ON sa.event_uuid = e.event_uuid
         WHERE sa.event_uuid=?1 ORDER BY sa.shift_start"
    ) { Ok(s) => s, Err(e) => return HttpResponse::InternalServerError().json(serde_json::json!({"error": format!("prepare: {e}")})) };
    let shifts: Vec<ShiftAssignment> = stmt.query_map([&event_uuid], |row| Ok(ShiftAssignment {
        shift_uuid: row.get(0)?, event_uuid: row.get(1)?, agent_uuid: row.get(2)?,
        role: row.get(3)?, zone: row.get(4)?, shift_start: row.get(5)?, shift_end: row.get(6)?,
        status: row.get(7)?, created_at: row.get(8)?, updated_at: row.get(9)?,
        agent_name: row.get(10).ok(), event_name: row.get(11).ok(),
    })).unwrap_or_else(|_| panic!()).filter_map(|r| r.ok()).collect();
    HttpResponse::Ok().json(shifts)
}

/// POST /api/events/{event_uuid}/shifts
async fn create_shift(data: web::Data<AppState>, path: web::Path<String>, body: web::Json<CreateShiftRequest>) -> HttpResponse {
    let event_uuid = path.into_inner();
    let conn = match lock_db(&data) { Ok(c) => c, Err(e) => return e };
    let uid = Uuid::new_v4().to_string();
    let now = Utc::now().to_rfc3339();

    if let Err(e) = conn.execute(
        "INSERT INTO shift_assignment (shift_uuid, event_uuid, agent_uuid, role, zone,
         shift_start, shift_end, status, created_at, updated_at)
         VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10)",
        rusqlite::params![uid, event_uuid, body.agent_uuid, body.role, body.zone,
            body.shift_start, body.shift_end, body.status, now, now],
    ) { return HttpResponse::InternalServerError().json(serde_json::json!({"error": format!("insert: {e}")})); }

    match conn.query_row(
        "SELECT sa.shift_uuid, sa.event_uuid, sa.agent_uuid, sa.role, sa.zone,
                sa.shift_start, sa.shift_end, sa.status, sa.created_at, sa.updated_at,
                a.name as agent_name, e.event_name as event_name
         FROM shift_assignment sa
         LEFT JOIN shift_agent a ON sa.agent_uuid = a.agent_uuid
         LEFT JOIN shift_event e ON sa.event_uuid = e.event_uuid
         WHERE sa.shift_uuid=?1", [&uid],
        |row| Ok(ShiftAssignment {
            shift_uuid: row.get(0)?, event_uuid: row.get(1)?, agent_uuid: row.get(2)?,
            role: row.get(3)?, zone: row.get(4)?, shift_start: row.get(5)?, shift_end: row.get(6)?,
            status: row.get(7)?, created_at: row.get(8)?, updated_at: row.get(9)?,
            agent_name: row.get(10).ok(), event_name: row.get(11).ok(),
        })
    ) {
        Ok(row) => HttpResponse::Created().json(row),
        Err(e) => HttpResponse::InternalServerError().json(serde_json::json!({"error": format!("readback: {e}")})),
    }
}

/// GET /api/events/{event_uuid}/conflicts — uses scheduler.rs engine
async fn detect_conflicts(data: web::Data<AppState>, path: web::Path<String>) -> HttpResponse {
    let event_uuid = path.into_inner();
    let conn = match lock_db(&data) { Ok(c) => c, Err(e) => return e };

    // Load event
    let event_row = match conn.query_row(
        "SELECT event_uuid, event_name, roles_required FROM shift_event WHERE event_uuid=?1",
        [&event_uuid], |row| Ok((row.get::<_,String>(0)?, row.get::<_,String>(1)?, row.get::<_,String>(2)?)),
    ) {
        Ok(r) => r,
        Err(_) => return HttpResponse::NotFound().json(serde_json::json!({"error":"event not found"})),
    };

    let roles_req: std::collections::HashMap<String, scheduler::RoleRequirement> =
        serde_json::from_str(&event_row.2).unwrap_or_default();

    let sched_event = scheduler::Event {
        event_uuid: event_row.0.clone(),
        event_name: event_row.1.clone(),
        roles_required: roles_req,
    };

    // Load agents
    let mut stmt = match conn.prepare(
        "SELECT agent_uuid, event_uuid, name, roles, max_hours_per_shift, max_hours_total, is_active
         FROM shift_agent WHERE event_uuid=?1 AND is_active=1"
    ) { Ok(s) => s, Err(e) => return HttpResponse::InternalServerError().json(serde_json::json!({"error": format!("prepare: {e}")})) };

    let agents: Vec<scheduler::Agent> = stmt.query_map([&event_uuid], |row| {
        let roles_str: String = row.get(3)?;
        let roles: Vec<String> = serde_json::from_str(&roles_str).unwrap_or_default();
        Ok(scheduler::Agent {
            agent_uuid: row.get(0)?, event_uuid: row.get(1)?, name: row.get(2)?,
            roles, max_hours_per_shift: row.get::<_, i32>(4)? as f64,
            max_hours_total: row.get::<_, i32>(5)? as f64, is_active: row.get::<_, i32>(6)? != 0,
        })
    }).unwrap_or_else(|_| panic!()).filter_map(|r| r.ok()).collect();

    // Load shifts
    let mut shift_stmt = match conn.prepare(
        "SELECT shift_uuid, event_uuid, agent_uuid, role, zone, shift_start, shift_end, status
         FROM shift_assignment WHERE event_uuid=?1"
    ) { Ok(s) => s, Err(e) => return HttpResponse::InternalServerError().json(serde_json::json!({"error": format!("prepare: {e}")})) };

    let shifts: Vec<scheduler::Shift> = shift_stmt.query_map([&event_uuid], |row| {
        Ok(scheduler::Shift {
            shift_uuid: row.get(0)?, event_uuid: row.get(1)?, agent_uuid: row.get(2)?,
            role: row.get(3)?, zone: row.get(4)?, shift_start: row.get(5)?,
            shift_end: row.get(6)?, status: row.get(7)?,
        })
    }).unwrap_or_else(|_| panic!()).filter_map(|r| r.ok()).collect();

    // Run scheduler engine
    let sc_conflicts = scheduler::detect_conflicts(&shifts, &agents, &sched_event);

    // Convert to API Conflict type
    let api_conflicts: Vec<Conflict> = sc_conflicts.into_iter().map(|c| Conflict {
        conflict_type: match c.conflict_type {
            scheduler::ConflictType::Overlap => "overlap".into(),
            scheduler::ConflictType::Understaffing => "understaffing".into(),
            scheduler::ConflictType::Overwork => "overwork".into(),
        },
        severity: match c.severity {
            scheduler::Severity::Critical => "critical".into(),
            scheduler::Severity::High => "high".into(),
            scheduler::Severity::Medium => "medium".into(),
            scheduler::Severity::Low => "low".into(),
        },
        message: c.message,
        agent_name: c.agent_name, agent_uuid: c.agent_uuid,
        shift_uuid: c.shift_uuid, shift_start: None, shift_end: None,
        role: None, needed: None, assigned: None, total_hours: None, max_hours: None,
    }).collect();

    let count = api_conflicts.len();
    HttpResponse::Ok().json(ConflictResponse { event_uuid, conflicts: api_conflicts, count })
}

/// POST /api/events/{event_uuid}/optimize — greedy schedule optimization
async fn optimize_schedule(data: web::Data<AppState>, path: web::Path<String>) -> HttpResponse {
    let event_uuid = path.into_inner();
    let conn = match lock_db(&data) { Ok(c) => c, Err(e) => return e };

    // Load event
    let event_row = match conn.query_row(
        "SELECT event_uuid, event_name, roles_required FROM shift_event WHERE event_uuid=?1",
        [&event_uuid], |row| Ok((row.get::<_,String>(0)?, row.get::<_,String>(1)?, row.get::<_,String>(2)?)),
    ) {
        Ok(r) => r,
        Err(_) => return HttpResponse::NotFound().json(serde_json::json!({"error":"event not found"})),
    };
    let roles_req: std::collections::HashMap<String, scheduler::RoleRequirement> =
        serde_json::from_str(&event_row.2).unwrap_or_default();
    let sched_event = scheduler::Event {
        event_uuid: event_row.0.clone(), event_name: event_row.1.clone(), roles_required: roles_req,
    };

    // Load agents
    let agents: Vec<scheduler::Agent> = match conn.prepare(
        "SELECT agent_uuid, event_uuid, name, roles, max_hours_per_shift, max_hours_total, is_active
         FROM shift_agent WHERE event_uuid=?1 AND is_active=1"
    ) {
        Ok(mut s) => s.query_map([&event_uuid], |row| {
            let roles_str: String = row.get(3)?;
            Ok(scheduler::Agent {
                agent_uuid: row.get(0)?, event_uuid: row.get(1)?, name: row.get(2)?,
                roles: serde_json::from_str(&roles_str).unwrap_or_default(),
                max_hours_per_shift: row.get::<_, i32>(4)? as f64,
                max_hours_total: row.get::<_, i32>(5)? as f64, is_active: row.get::<_, i32>(6)? != 0,
            })
        }).unwrap_or_else(|_| panic!()).filter_map(|r| r.ok()).collect(),
        Err(e) => return HttpResponse::InternalServerError().json(serde_json::json!({"error": format!("prepare agents: {e}")})),
    };

    // Load shifts
    let shifts: Vec<scheduler::Shift> = match conn.prepare(
        "SELECT shift_uuid, event_uuid, agent_uuid, role, zone, shift_start, shift_end, status
         FROM shift_assignment WHERE event_uuid=?1"
    ) {
        Ok(mut s) => s.query_map([&event_uuid], |row| Ok(scheduler::Shift {
            shift_uuid: row.get(0)?, event_uuid: row.get(1)?, agent_uuid: row.get(2)?,
            role: row.get(3)?, zone: row.get(4)?, shift_start: row.get(5)?,
            shift_end: row.get(6)?, status: row.get(7)?,
        })).unwrap_or_else(|_| panic!()).filter_map(|r| r.ok()).collect(),
        Err(e) => return HttpResponse::InternalServerError().json(serde_json::json!({"error": format!("prepare shifts: {e}")})),
    };

    let result = scheduler::optimize_schedule(&shifts, &agents, &sched_event);

    // Write optimized shifts back to DB
    let now = Utc::now().to_rfc3339();
    for shift in &result.optimized_shifts {
        let _ = conn.execute(
            "UPDATE shift_assignment SET agent_uuid=?1, updated_at=?2 WHERE shift_uuid=?3",
            rusqlite::params![shift.agent_uuid, now, shift.shift_uuid],
        );
    }

    HttpResponse::Ok().json(OptimizeResponse {
        event_uuid: event_uuid.clone(),
        original_conflicts: result.original_conflicts,
        remaining_conflicts: result.remaining_conflicts,
        adaptations: result.adaptations_applied,
    })
}

/// GET /api/events/{event_uuid}/export/csv
async fn export_csv(data: web::Data<AppState>, path: web::Path<String>) -> HttpResponse {
    let event_uuid = path.into_inner();
    let conn = match lock_db(&data) { Ok(c) => c, Err(e) => return e };
    let event_name: String = conn.query_row(
        "SELECT event_name FROM shift_event WHERE event_uuid=?1", [&event_uuid], |row| row.get(0),
    ).unwrap_or_else(|_| "Unknown".into());

    let mut stmt = match conn.prepare(
        "SELECT a.name, sa.role, sa.zone, sa.shift_start, sa.shift_end, sa.status
         FROM shift_assignment sa
         LEFT JOIN shift_agent a ON sa.agent_uuid = a.agent_uuid
         WHERE sa.event_uuid=?1 ORDER BY sa.shift_start"
    ) { Ok(s) => s, Err(e) => return HttpResponse::InternalServerError().json(serde_json::json!({"error": format!("prepare: {e}")})) };

    let rows: Vec<(String, String, String, String, String, String)> = stmt.query_map([&event_uuid], |row| {
        Ok((
            row.get::<_, String>(0).unwrap_or_default(),
            row.get::<_, String>(1).unwrap_or_default(),
            row.get::<_, String>(2).unwrap_or_default(),
            row.get::<_, String>(3).unwrap_or_default(),
            row.get::<_, String>(4).unwrap_or_default(),
            row.get::<_, String>(5).unwrap_or_default(),
        ))
    }).unwrap_or_else(|_| panic!()).filter_map(|r| r.ok()).collect();

    let mut csv = String::from("Agent Name,Role,Zone,Shift Start,Shift End,Status\n");
    for r in &rows { csv.push_str(&format!("{},{},{},{},{},{}\n", r.0, r.1, r.2, r.3, r.4, r.5)); }
    let fname = format!("{}_schedule.csv", event_name.replace(' ', "_"));
    HttpResponse::Ok()
        .insert_header(("Content-Type", "text/csv"))
        .insert_header(("Content-Disposition", format!("attachment; filename=\"{}\"", fname)))
        .body(csv)
}

/// Serve index.html
async fn index() -> HttpResponse {
    match std::fs::read_to_string(Path::new("../index.html")) {
        Ok(content) => HttpResponse::Ok().insert_header(("Content-Type", "text/html")).body(content),
        Err(_) => HttpResponse::NotFound().body("index.html not found"),
    }
}

/// PUT /api/agents/{agent_uuid}
async fn update_agent(data: web::Data<AppState>, path: web::Path<String>, body: web::Json<serde_json::Value>) -> HttpResponse {
    let agent_uuid = path.into_inner();
    let conn = match lock_db(&data) { Ok(c) => c, Err(e) => return e };
    let b = body.into_inner();
    let mut fields: Vec<String> = Vec::new();
    let mut params: Vec<Box<dyn rusqlite::types::ToSql>> = Vec::new();

    for key in &["name", "email", "phone"] {
        if let Some(val) = b.get(key).and_then(|v| v.as_str()) {
            fields.push(format!("{} = ?", key));
            params.push(Box::new(val.to_string()));
        }
    }
    for key in &["max_hours_per_shift", "max_hours_total", "is_active"] {
        if let Some(val) = b.get(key).and_then(|v| v.as_i64()) {
            fields.push(format!("{} = ?", key));
            params.push(Box::new(val));
        }
    }
    for key in &["roles", "preferences", "skills"] {
        if let Some(val) = b.get(key) {
            fields.push(format!("{} = ?", key));
            params.push(Box::new(val.to_string()));
        }
    }
    if fields.is_empty() { return HttpResponse::BadRequest().json(serde_json::json!({"error": "no fields"})); }
    params.push(Box::new(agent_uuid.clone()));
    let sql = format!("UPDATE shift_agent SET {} WHERE agent_uuid = ?", fields.join(", "));
    let param_refs: Vec<&dyn rusqlite::types::ToSql> = params.iter().map(|p| p.as_ref()).collect();
    if let Err(e) = conn.execute(&sql, param_refs.as_slice()) {
        return HttpResponse::InternalServerError().json(serde_json::json!({"error": format!("update: {e}")}));
    }
    audit(&conn, "shift_agent", &agent_uuid, "UPDATE", "", "");
    match conn.query_row(
        "SELECT agent_uuid, event_uuid, name, email, phone, roles,
                max_hours_per_shift, max_hours_total, preferences, skills, is_active
         FROM shift_agent WHERE agent_uuid=?1", [&agent_uuid],
        |row| Ok(Agent {
            agent_uuid: row.get(0)?, event_uuid: row.get(1)?, name: row.get(2)?,
            email: row.get(3)?, phone: row.get(4)?, roles: row.get(5)?,
            max_hours_per_shift: row.get(6)?, max_hours_total: row.get(7)?,
            preferences: row.get(8)?, skills: row.get(9)?, is_active: row.get(10)?,
        })
    ) {
        Ok(row) => HttpResponse::Ok().json(row),
        Err(e) => HttpResponse::InternalServerError().json(serde_json::json!({"error": format!("readback: {e}")})),
    }
}

/// DELETE /api/agents/{agent_uuid} — soft-delete (sets is_active=0)
async fn delete_agent(data: web::Data<AppState>, path: web::Path<String>) -> HttpResponse {
    let agent_uuid = path.into_inner();
    let conn = match lock_db(&data) { Ok(c) => c, Err(e) => return e };
    audit(&conn, "shift_agent", &agent_uuid, "SOFT_DELETE", "", "");
    if let Err(e) = conn.execute("UPDATE shift_agent SET is_active=0 WHERE agent_uuid=?1", [&agent_uuid]) {
        return HttpResponse::InternalServerError().json(serde_json::json!({"error": format!("soft-delete: {e}")}));
    }
    HttpResponse::Ok().json(StatusResponse { status: "deactivated".to_string() })
}

/// PUT /api/shifts/{shift_uuid}
async fn update_shift(data: web::Data<AppState>, path: web::Path<String>, body: web::Json<serde_json::Value>) -> HttpResponse {
    let shift_uuid = path.into_inner();
    let conn = match lock_db(&data) { Ok(c) => c, Err(e) => return e };
    let now = Utc::now().to_rfc3339();
    let b = body.into_inner();
    let mut fields: Vec<String> = Vec::new();
    let mut params: Vec<Box<dyn rusqlite::types::ToSql>> = Vec::new();
    for key in &["agent_uuid", "role", "zone", "shift_start", "shift_end", "status"] {
        if let Some(val) = b.get(key).and_then(|v| v.as_str()) {
            fields.push(format!("{} = ?", key));
            params.push(Box::new(val.to_string()));
        }
    }
    if fields.is_empty() { return HttpResponse::BadRequest().json(serde_json::json!({"error": "no fields"})); }
    fields.push("updated_at = ?".to_string());
    params.push(Box::new(now));
    params.push(Box::new(shift_uuid.clone()));
    let sql = format!("UPDATE shift_assignment SET {} WHERE shift_uuid = ?", fields.join(", "));
    let param_refs: Vec<&dyn rusqlite::types::ToSql> = params.iter().map(|p| p.as_ref()).collect();
    if let Err(e) = conn.execute(&sql, param_refs.as_slice()) {
        return HttpResponse::InternalServerError().json(serde_json::json!({"error": format!("update: {e}")}));
    }
    match conn.query_row(
        "SELECT sa.shift_uuid, sa.event_uuid, sa.agent_uuid, sa.role, sa.zone,
                sa.shift_start, sa.shift_end, sa.status, sa.created_at, sa.updated_at,
                a.name as agent_name, e.event_name as event_name
         FROM shift_assignment sa
         LEFT JOIN shift_agent a ON sa.agent_uuid = a.agent_uuid
         LEFT JOIN shift_event e ON sa.event_uuid = e.event_uuid
         WHERE sa.shift_uuid=?1", [&shift_uuid],
        |row| Ok(ShiftAssignment {
            shift_uuid: row.get(0)?, event_uuid: row.get(1)?, agent_uuid: row.get(2)?,
            role: row.get(3)?, zone: row.get(4)?, shift_start: row.get(5)?, shift_end: row.get(6)?,
            status: row.get(7)?, created_at: row.get(8)?, updated_at: row.get(9)?,
            agent_name: row.get(10).ok(), event_name: row.get(11).ok(),
        })
    ) {
        Ok(row) => HttpResponse::Ok().json(row),
        Err(e) => HttpResponse::InternalServerError().json(serde_json::json!({"error": format!("readback: {e}")})),
    }
}

/// DELETE /api/shifts/{shift_uuid}
async fn delete_shift(data: web::Data<AppState>, path: web::Path<String>) -> HttpResponse {
    let shift_uuid = path.into_inner();
    let conn = match lock_db(&data) { Ok(c) => c, Err(e) => return e };
    if let Err(e) = conn.execute("DELETE FROM shift_assignment WHERE shift_uuid=?1", [&shift_uuid]) {
        return HttpResponse::InternalServerError().json(serde_json::json!({"error": format!("delete: {e}")}));
    }
    HttpResponse::Ok().json(StatusResponse { status: "deleted".to_string() })
}

/// GET /api/events/{event_uuid}/export/xlsx — DEPRECATED, returns CSV (honest label)
async fn export_xlsx(data: web::Data<AppState>, path: web::Path<String>) -> HttpResponse {
    export_csv(data, path).await
}

// ======================================================================
// Main
// ======================================================================
#[actix_web::main]
async fn main() -> std::io::Result<()> {
    let db_path = std::env::var("SHIFT_SCHEDULING_DB").unwrap_or_else(|_| "../shift_scheduling.db".to_string());
    let conn = init_db(&db_path);
    let data = web::Data::new(AppState { db: Mutex::new(conn) });

    println!("  GEE OKAY CHALLENGED CHAMPIONS v0.2.0");
    println!("  DB: {} (SQLite, FK=ON, WAL)", db_path);
    println!("  http://127.0.0.1:8080");
    println!();

    HttpServer::new(move || {
        App::new()
            .app_data(data.clone())
            .route("/", web::get().to(index))
            .route("/api/health", web::get().to(health))
            .route("/api/events", web::get().to(list_events))
            .route("/api/events", web::post().to(create_event))
            .route("/api/events/{event_uuid}", web::get().to(get_event))
            .route("/api/events/{event_uuid}", web::put().to(update_event))
            .route("/api/events/{event_uuid}", web::delete().to(delete_event))
            .route("/api/events/{event_uuid}/agents", web::get().to(list_agents))
            .route("/api/events/{event_uuid}/agents", web::post().to(create_agent))
            .route("/api/agents/{agent_uuid}", web::put().to(update_agent))
            .route("/api/agents/{agent_uuid}", web::delete().to(delete_agent))
            .route("/api/events/{event_uuid}/shifts", web::get().to(list_shifts))
            .route("/api/events/{event_uuid}/shifts", web::post().to(create_shift))
            .route("/api/shifts/{shift_uuid}", web::put().to(update_shift))
            .route("/api/shifts/{shift_uuid}", web::delete().to(delete_shift))
            .route("/api/events/{event_uuid}/conflicts", web::get().to(detect_conflicts))
            .route("/api/events/{event_uuid}/optimize", web::post().to(optimize_schedule))
            .route("/api/events/{event_uuid}/export/csv", web::get().to(export_csv))
            .route("/api/events/{event_uuid}/export/xlsx", web::get().to(export_xlsx))
    })
    .bind("127.0.0.1:8080")?
    .run()
    .await
}
