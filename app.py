import streamlit as st
import pandas as pd
from datetime import datetime


from database.db import get_connection
from database.init_db import initialize_database
from database.seed_db import seed_database
from modules.ticket_manager import create_ticket, get_all_tickets
from modules.assignment import assign_ticket
from modules.sla_manager import calculate_sla
from modules.status_manager import update_ticket_status
from modules.escalation import escalate_ticket
from modules.tickets import get_ticket_history

st.set_page_config(
    page_title="EnterpriseDesk",
    page_icon="🎫",
    layout="wide"
)

st.title("🎫 EnterpriseDesk")
st.caption("Enterprise IT Service Desk & SLA Management Simulator")

# Fetch dashboard data
def load_dashboard_data():
    connection = get_connection()

    tickets = connection.execute("""
        SELECT
            t.ticket_id,
            t.subject,
            t.ticket_type,
            t.category,
            t.priority,
            t.status,
            t.created_at,
            e.employee_name,
            e.department
        FROM tickets t
        JOIN employees e ON t.employee_id = e.employee_id
        ORDER BY t.created_at DESC
    """).fetchall()

    employees = connection.execute("""
        SELECT employee_id, employee_name, department
        FROM employees
        ORDER BY employee_name
    """).fetchall()

    connection.close()

    return [dict(row) for row in tickets], [dict(row) for row in employees]

initialize_database()
seed_database()

tickets, employees = load_dashboard_data()

# Sidebar navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Select a section",
    ["Dashboard", "Create Ticket", "Assign Ticket", "Update Ticket", "Escalate Ticket", "Ticket History", "SLA Monitoring", "All Tickets"]
)


if page == "Dashboard":

    st.header("Service Desk Overview")

    total = len(tickets)
    open_tickets = sum(1 for t in tickets if t["status"] == "Open")
    assigned = sum(1 for t in tickets if t["status"] == "Assigned")
    in_progress = sum(1 for t in tickets if t["status"] == "In Progress")
    pending = sum(1 for t in tickets if t["status"] == "Pending")
    escalated = sum(1 for t in tickets if t["status"] == "Escalated")
    resolved = sum(1 for t in tickets if t["status"] == "Resolved")
    closed = sum(1 for t in tickets if t["status"] == "Closed")

    st.subheader("Ticket KPIs")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Tickets", total)
    col2.metric("Open", open_tickets)
    col3.metric("Assigned", assigned)
    col4.metric("In Progress", in_progress)

    col5, col6, col7 = st.columns(3)
    col5.metric("Pending", pending)
    col6.metric("Escalated", escalated)
    col7.metric("Resolved", resolved)

    st.metric("Closed Tickets", closed)

    st.divider()

    if tickets:

        st.subheader("Ticket Status Distribution")

        status_data = pd.DataFrame([
            {"Status": status, "Tickets": count}
            for status, count in [
                ("Open", open_tickets),
                ("Assigned", assigned),
                ("In Progress", in_progress),
                ("Pending", pending),
                ("Escalated", escalated),
                ("Resolved", resolved),
                ("Closed", closed)
            ]
        ])

        st.bar_chart(status_data.set_index("Status"))

        st.subheader("Priority Distribution")

        priority_data = pd.DataFrame([
            {
                "Priority": priority,
                "Tickets": sum(
                    1 for t in tickets if t["priority"] == priority
                )
            }
            for priority in ["P1", "P2", "P3", "P4"]
        ])

        st.bar_chart(priority_data.set_index("Priority"))

        st.divider()

        st.subheader("Agent Workload")

        connection = get_connection()

        agent_workload = connection.execute("""
    SELECT
        t.ticket_id,
        t.subject,
        t.status,
        a.agent_name,
        a.support_level
    FROM tickets t
    LEFT JOIN agents a
        ON t.assigned_agent_id = a.agent_id
    ORDER BY t.ticket_id
""").fetchall()
        connection.close()

        st.dataframe(pd.DataFrame([dict(row) for row in agent_workload]))

        st.divider()

        st.subheader("Recent Tickets")

        st.dataframe(
            pd.DataFrame(tickets),
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No tickets have been created yet.")

elif page == "Create Ticket":

    st.header("Register a New Ticket")

    with st.form("create_ticket_form"):

        employee_options = {
            f'{e["employee_name"]} — {e["department"]}': e["employee_id"]
            for e in employees
        }

        selected_employee = st.selectbox(
            "Employee",
            list(employee_options.keys())
        )

        subject = st.text_input("Ticket Subject")
        description = st.text_area("Describe the issue or request")

        ticket_type = st.selectbox(
            "Ticket Type",
            ["Incident", "Service Request"]
        )

        category = st.selectbox(
            "Category",
            ["Network", "Hardware", "Software", "Access", "Email", "Other"]
        )

        priority = st.selectbox(
            "Priority",
            ["P1", "P2", "P3", "P4"],
            index=2
        )

        submitted = st.form_submit_button("Create Ticket")

        if submitted:

            if not subject.strip() or not description.strip():
                st.error("Please enter both a subject and description.")

            else:
                try:
                    ticket_id = create_ticket(
                        employee_id=employee_options[selected_employee],
                        subject=subject.strip(),
                        description=description.strip(),
                        ticket_type=ticket_type,
                        category=category,
                        priority=priority
                    )

                    st.success(f"Ticket #{ticket_id} created successfully!")

                except Exception as error:
                    st.error(f"Could not create ticket: {error}")
elif page == "Assign Ticket":

    st.header("Assign Ticket to Support Agent")

    connection = get_connection()

    agents = connection.execute("""
        SELECT agent_id, agent_name, support_level, specialization
        FROM agents
        WHERE is_available = 1
        ORDER BY support_level, agent_name
    """).fetchall()

    connection.close()

    if not tickets:
        st.info("No tickets available for assignment.")

    elif not agents:
        st.warning("No available support agents.")

    else:
        ticket_options = {
            f'#{t["ticket_id"]} — {t["subject"]} ({t["status"]})': t["ticket_id"]
            for t in tickets
            if t["status"] != "Closed"
        }

        agent_options = {
            f'{a["agent_name"]} — {a["support_level"]} ({a["specialization"]})': a["agent_id"]
            for a in agents
        }

        if not ticket_options:
            st.info("No tickets available for assignment.")

        else:
            with st.form("assign_ticket_form"):

                selected_ticket = st.selectbox(
                    "Select Ticket",
                    list(ticket_options.keys())
                   
                )

                selected_agent = st.selectbox(
                    "Select Available Agent",
                    list(agent_options.keys())
                )

                submitted = st.form_submit_button("Assign Ticket")

                if submitted:
                    try:
                        result = assign_ticket(
                            ticket_id=ticket_options[selected_ticket],
                            agent_id=agent_options[selected_agent]
                        )

                        st.success("Ticket assigned successfully!")
                        st.write("Ticket ID:", result["ticket_id"])
                        st.write("Assigned Agent:", result["agent_name"])
                        st.write("Support Level:", result["support_level"])
                        st.write("Status:", result["status"])

                    except Exception as error:
                        st.error(f"Assignment failed: {error}")
elif page == "Update Ticket":

    st.header("Update Ticket Status")

    if not tickets:
        st.info("No tickets available.")

    else:
        ticket_ids = [ticket["ticket_id"] for ticket in tickets]

        selected_ticket = st.selectbox(
    "Select Ticket",
    ticket_ids,
    format_func=lambda ticket_id: next(
        f'#{ticket["ticket_id"]} — {ticket["subject"]} ({ticket["status"]})'
        for ticket in tickets
        if ticket["ticket_id"] == ticket_id
    ),
    key="update_ticket_select"
)

        current_ticket = next(
            ticket for ticket in tickets
            if ticket["ticket_id"] == selected_ticket
        )

        st.write("Current Status:", current_ticket["status"])

        status_options = [
            "Open",
            "Assigned",
            "In Progress",
            "Pending",
            "Escalated",
            "Resolved",
            "Closed"
        ]

        available_statuses = [
            status for status in status_options
            if status != current_ticket["status"]
        ]

        with st.form("update_ticket_form"):

            new_status = st.selectbox(
    "New Status",
    available_statuses,
    key="update_status_select"
)
            performed_by = st.text_input(
                "Updated By",
                value="Service Desk Agent"
            )

            notes = st.text_area("Update Notes")

            submitted = st.form_submit_button("Update Status")

            if submitted:

                if not performed_by.strip():
                    st.error("Please enter who is updating the ticket.")

                else:
                    try:
                        result = update_ticket_status(
                            selected_ticket,
                            new_status,
                            performed_by,
                            notes
                        )

                        st.success(
                            f"Ticket #{selected_ticket} updated to {new_status}."
                        )


                    except Exception as error:
                        st.error(f"Could not update ticket: {error}")
elif page == "Escalate Ticket":

    st.header("Ticket Escalation")

    if not tickets:
        st.info("No tickets available.")

    else:
        ticket_ids = [
            ticket["ticket_id"]
            for ticket in tickets
            if ticket["status"] not in ["Resolved", "Closed"]
        ]

        if not ticket_ids:
            st.info("No tickets available for escalation.")

        else:
            selected_ticket = st.selectbox(
                "Select Ticket to Escalate",
                ticket_ids,
                format_func=lambda ticket_id: next(
                    f'#{ticket["ticket_id"]} — {ticket["subject"]} ({ticket["status"]})'
                    for ticket in tickets
                    if ticket["ticket_id"] == ticket_id
                ),
                key="escalate_ticket_select"
            )

            with st.form("escalate_ticket_form"):

                reason = st.text_area("Escalation Reason")

                submitted = st.form_submit_button("Escalate Ticket")

                if submitted:

                    if not reason.strip():
                        st.error("Please provide an escalation reason.")

                    else:
                        try:
                            result = escalate_ticket(
                                selected_ticket,
                                reason
                            )

                            st.success(
                                f'Ticket #{selected_ticket} escalated successfully!'
                            )

                            st.write("Escalation Details:", result)

                        except Exception as error:
                            st.error(f"Could not escalate ticket: {error}")
elif page == "Ticket History":

    st.header("Ticket History / Audit Trail")

    if not tickets:
        st.info("No tickets available.")

    else:
        ticket_ids = [ticket["ticket_id"] for ticket in tickets]

        selected_ticket = st.selectbox(
            "Select Ticket",
            ticket_ids,
            key="history_ticket_select"
        )

        history = get_ticket_history(selected_ticket)

        if history:
            st.dataframe(
                pd.DataFrame(history),
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info("No history available for this ticket.")
elif page == "SLA Monitoring":

    st.header("SLA Monitoring")

    if not tickets:
        st.info("No tickets available for SLA monitoring.")

    else:
        st.subheader("Ticket SLA Deadlines")

        for ticket in tickets:
            try:
                sla = calculate_sla(ticket["ticket_id"])

                with st.expander(
                    f'Ticket #{ticket["ticket_id"]} — {ticket["subject"]}'
                ):
                    st.write("Priority:", sla["priority"])
                    st.write("Created At:", sla["created_at"])
                    st.write("Response Deadline:", sla["response_deadline"])
                    st.write("Resolution Deadline:", sla["resolution_deadline"])

                    current_time = datetime.now()

                    response_breached = (
                        ticket["status"] == "Open"
                        and current_time > sla["response_deadline"]
                    )

                    resolution_breached = (
                        ticket["status"] not in ["Resolved", "Closed"]
                        and current_time > sla["resolution_deadline"]
                    )

                    st.divider()

                    st.write("Response SLA:")
                    if response_breached:
                        st.error("Response SLA Breached")
                    else:
                        st.success("Response SLA Within Target")

                    st.write("Resolution SLA:")
                    if resolution_breached:
                        st.error("Resolution SLA Breached")
                    else:
                        st.success("Resolution SLA Within Target")

            except Exception as error:
                st.error(
                    f'Could not calculate SLA for Ticket #{ticket["ticket_id"]}: {error}'
                )
elif page == "All Tickets":
    st.header("Ticket Register")

    if tickets:

        ticket_df = pd.DataFrame(tickets)

        search = st.text_input("Search by ticket subject or employee")

        if search:
            ticket_df = ticket_df[
                ticket_df["subject"].str.contains(search, case=False, na=False)
                | ticket_df["employee_name"].str.contains(search, case=False, na=False)
            ]

        status_filter = st.selectbox(
            "Filter by Status",
            ["All"] + sorted(set(t["status"] for t in tickets))
        )

        if status_filter != "All":
            ticket_df = ticket_df[ticket_df["status"] == status_filter]

        st.dataframe(ticket_df, use_container_width=True, hide_index=True)

    else:
        st.info("No tickets available.")

st.sidebar.divider()
st.sidebar.caption("EnterpriseDesk | Portfolio Project")