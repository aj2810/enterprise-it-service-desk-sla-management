# EnterpriseDesk — IT Service Desk & SLA Management Simulator

**Python · Streamlit · SQLite · SQL · Pandas**

<p align="left">
  <a href="https://enterprise-it-service-desk-sla-management-fosasyakckqyehq4psgu.streamlit.app/"><strong>Open the live application →</strong></a>
  &nbsp; | &nbsp;
  <a href="https://github.com/aj2810/enterprise-it-service-desk-sla-management">View source code</a>
</p>

EnterpriseDesk is a portfolio application that simulates common IT service-desk workflows, from incident and service-request registration through assignment, status updates, escalation, SLA deadline monitoring and ticket history.

> **Project scope:** This is a learning / portfolio simulator, not a production ITSM platform. It uses local SQLite storage and simplified demonstration SLA rules.

## What you can explore

- **Create tickets:** register incidents and service requests with a subject, description, category and priority (P1–P4).
- **Assign agents:** assign open tickets to available support agents and record assignment history.
- **Manage ticket status:** move tickets through Open, Assigned, In Progress, Pending, Escalated, Resolved and Closed states.
- **Escalate support:** demonstrate L1-to-L2 and L2-to-L3 escalation, including reassignment to an available agent at the next support level.
- **Monitor SLA deadlines:** calculate response and resolution deadlines from ticket creation time and the configured priority policy.
- **Review ticket history:** inspect recorded creation, assignment, status-change and escalation events.
- **View operations dashboard:** review ticket totals, status and priority distributions, agent workload and recent tickets.
- **Search and filter:** find tickets in the register and filter the displayed list by status.

## Demonstration SLA policy

| Priority | Response deadline | Resolution deadline |
|---|---:|---:|
| P1 | 15 minutes | 4 hours |
| P2 | 30 minutes | 8 hours |
| P3 | 4 hours | 24 hours |
| P4 | 8 hours | 72 hours |

The application calculates deadlines from the ticket's creation timestamp. The response-breach indicator is a simplified demonstration rule: it flags an overdue response deadline while a ticket is still Open. It does not record an actual first-response timestamp or implement a complete enterprise SLA measurement engine.

## Technology stack

- **Python** — application logic and workflow modules
- **Streamlit** — interactive web interface
- **SQLite** — relational data storage
- **SQL** — database schema, queries, joins and updates
- **Pandas** — dashboard tables and reporting

## Application sections

1. Dashboard
2. Create Ticket
3. Assign Ticket
4. Update Ticket
5. Escalate Ticket
6. Ticket History
7. SLA Monitoring
8. All Tickets

## Project structure

```text
.
├── app.py
├── requirements.txt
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
└── modules/
    ├── assignment.py
    ├── escalation.py
    ├── sla.py
    ├── sla_manager.py
    ├── status_manager.py
    ├── ticket_manager.py
    └── tickets.py
```

## Run locally

### Prerequisites

- Python 3.10 or later
- Git

### 1. Clone the repository

```bash
git clone https://github.com/aj2810/enterprise-it-service-desk-sla-management.git
cd enterprise-it-service-desk-sla-management
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Initialise and seed the database

```bash
python database/init_db.py
python database/seed_db.py
```

### 5. Launch the application

```bash
streamlit run app.py
```

Streamlit normally opens the application at `http://localhost:8501`.

## Testing and verification

The repository includes small workflow checks for ticket creation, assignment, escalation, status updates, SLA calculation and database verification. The application was also manually checked against its primary workflows, including ticket creation, assignment, status changes, escalation, ticket history and SLA breach display.

## Current scope and limitations

- Uses SQLite rather than a managed production database.
- Does not integrate with ServiceNow, Jira Service Management or other external ITSM platforms.
- Does not implement enterprise authentication or role-based access control.
- Does not send email or notification alerts.
- Uses simplified priority-based SLA deadlines; business calendars, pauses, actual first-response timestamps and complex SLA policies are outside the current scope.
- Cloud-hosted SQLite persistence depends on the hosting environment and should not be treated as production-grade storage.

## Skills demonstrated

**Python application logic · Streamlit · SQLite · SQL · CRUD workflows · Relational data modelling · IT service-desk processes · Ticket lifecycle management · SLA deadline calculations · Escalation workflows · Functional testing**

## Author

**Ajinkya Girase**

- [GitHub](https://github.com/aj2810)
- [LinkedIn](https://www.linkedin.com/in/ajinkya-girase/)
- [Email](mailto:ajinkyagirase8@gmail.com)

---

*Built as a hands-on portfolio project to demonstrate foundational IT Service Desk, Application Support, IT Operations, Python and SQL skills.*
