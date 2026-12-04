CREATE TABLE IF NOT EXISTS employees (
    employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    department TEXT,
    location TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS agents (
    agent_id INTEGER PRIMARY KEY AUTOINCREMENT,
    agent_name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    support_level TEXT NOT NULL
        CHECK (support_level IN ('L1', 'L2', 'L3')),
    specialization TEXT,
    is_available INTEGER DEFAULT 1
        CHECK (is_available IN (0, 1)),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS tickets (
    ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id INTEGER NOT NULL,
    assigned_agent_id INTEGER,
    subject TEXT NOT NULL,
    description TEXT NOT NULL,
    ticket_type TEXT NOT NULL
        CHECK (ticket_type IN ('Incident', 'Service Request')),
    category TEXT,
    priority TEXT NOT NULL DEFAULT 'P3'
        CHECK (priority IN ('P1', 'P2', 'P3', 'P4')),
    status TEXT NOT NULL DEFAULT 'Open'
        CHECK (status IN (
            'Open',
            'Assigned',
            'In Progress',
            'Pending',
            'Escalated',
            'Resolved',
            'Closed'
        )),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    resolved_at DATETIME,

    FOREIGN KEY (employee_id)
        REFERENCES employees(employee_id),

    FOREIGN KEY (assigned_agent_id)
        REFERENCES agents(agent_id)
);

CREATE TABLE IF NOT EXISTS sla_policies (
    sla_id INTEGER PRIMARY KEY AUTOINCREMENT,
    priority TEXT UNIQUE NOT NULL
        CHECK (priority IN ('P1', 'P2', 'P3', 'P4')),
    response_time_minutes INTEGER NOT NULL,
    resolution_time_minutes INTEGER NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS ticket_assignments (
    assignment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    ticket_id INTEGER NOT NULL,
    agent_id INTEGER NOT NULL,
    support_level TEXT NOT NULL
        CHECK (support_level IN ('L1', 'L2', 'L3')),
    assigned_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    unassigned_at DATETIME,
    escalation_reason TEXT,

    FOREIGN KEY (ticket_id)
        REFERENCES tickets(ticket_id),

    FOREIGN KEY (agent_id)
        REFERENCES agents(agent_id)
);

CREATE TABLE IF NOT EXISTS ticket_history (
    history_id INTEGER PRIMARY KEY AUTOINCREMENT,
    ticket_id INTEGER NOT NULL,
    action TEXT NOT NULL,
    old_value TEXT,
    new_value TEXT,
    performed_by TEXT,
    notes TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (ticket_id)
        REFERENCES tickets(ticket_id)
);