# EnterpriseDesk – Enterprise IT Service Desk & SLA Management Simulator

A Python-based IT Service Desk application built with Streamlit and SQLite. EnterpriseDesk simulates common IT support operations, including ticket management, agent assignment, SLA monitoring, escalation workflows, and ticket audit history.

## Project Overview

EnterpriseDesk demonstrates how an IT service desk can manage incidents and service requests throughout their lifecycle, from ticket creation to resolution.

The application provides an interactive dashboard to monitor ticket statuses, priorities, SLA deadlines, and agent workloads.

**Project type:** Portfolio / Learning Project  
**Application:** IT Service Desk & SLA Management Simulator

## Technology Stack

- **Python** – Application logic and backend operations
- **Streamlit** – Interactive web interface
- **SQLite** – Relational database
- **Pandas** – Data handling and tabular reporting
- **Plotly** – Data visualization (where implemented)
- **SQL** – Data retrieval, filtering, joins, and database operations

## Key Features

### 1. Ticket Management
- Create incidents and service requests.
- Categorize tickets by issue type.
- Assign priority levels (P1–P4).
- View and filter existing tickets.

### 2. Agent Assignment
- Assign tickets to available support agents.
- Track agent assignments and support levels.
- Monitor active ticket workloads.

### 3. SLA Monitoring
- Calculate response and resolution deadlines based on ticket priority.
- Display SLA deadlines.
- Identify potential SLA breaches.

Configured demonstration SLA targets:

| Priority | Response Target | Resolution Target |
|---|---:|---:|
| P1 | 15 minutes | 4 hours |
| P2 | 30 minutes | 8 hours |
| P3 | 4 hours | 24 hours |
| P4 | 8 hours | 72 hours |

### 4. Ticket Status Management
Manage ticket progress through statuses such as:
- Open
- Assigned
- In Progress
- Pending
- Escalated
- Resolved
- Closed

### 5. Escalation Management
- Escalate tickets from L1 to L2 and L2 to L3.
- Assign tickets to the next support level.
- Record escalation reasons and history.

### 6. Ticket History / Audit Trail
- Maintain a record of ticket creation.
- Track assignments and status changes.
- Record escalation events.
- Capture action details and notes.

### 7. Operational Dashboard
- Monitor ticket KPIs.
- Visualize ticket status distribution.
- View priority distribution.
- Monitor agent workloads.
- Review recent tickets.

## Project Structure

```text
EnterpriseDesk/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── database/
│   ├── db.py
│   ├── init_db.py
│   ├── schema.sql
│   ├── seed_db.py
│   ├── test_assignment.py
│   ├── test_escalation.py
│   ├── test_sla.py
│   ├── test_status.py
│   ├── test_ticket.py
│   └── verify_db.py
│
└── modules/
    ├── assignment.py
    ├── escalation.py
    ├── sla.py
    ├── sla_manager.py
    ├── status_manager.py
    ├── ticket_manager.py
    └── tickets.py
```

## Installation and Setup

### Prerequisites
- Python 3.10 or later
- Git
- Visual Studio Code (recommended)

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd EnterpriseDesk
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Initialize and seed the database

Use the database initialization and seed scripts included in the project:

```bash
python database/init_db.py
python database/seed_db.py
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser, generally at:

```text
http://localhost:8501
```

## Testing and Verification

The project has undergone manual functional testing of the primary workflows, including:

- Ticket creation
- Agent assignment
- SLA deadline calculation
- Ticket status updates
- L1-to-L2 escalation
- Ticket history and audit trail
- Ticket resolution
- Dashboard KPI updates

Python compilation was also checked using:

```bash
python -m compileall app.py database modules
```

Dependency consistency was checked using:

```bash
python -m pip check
```

## Current Scope and Limitations

This is a portfolio demonstration and simulated service desk environment, not a production ITSM platform.

- Uses locally stored SQLite data.
- Does not currently integrate with ServiceNow, Jira Service Management, or other external ITSM platforms.
- Does not implement enterprise authentication or role-based access control.
- Does not send real email or notification alerts.
- SLA calculations use simplified demonstration rules and do not implement a full first-response measurement engine.
- Cloud deployment requires consideration of SQLite persistence and hosting limitations.

## Learning Outcomes

This project demonstrates practical application of:

- Python programming and modular application design
- Relational database design and SQLite
- SQL queries and database relationships
- CRUD operations
- IT service management workflows
- SLA tracking and escalation logic
- Data handling and dashboard reporting
- Functional testing and debugging

## Author

**Ajinkya Girase**

GitHub: https://github.com/aj2810

LinkedIn: https://www.linkedin.com/in/ajinkya-girase/

---

*Built as a hands-on portfolio project to demonstrate foundational IT Service Desk, Application Support, Python, SQL, and operational reporting skills.*