from datetime import datetime, timedelta
from database.db import get_connection


def calculate_sla(ticket_id):
    connection = get_connection()

    try:
        ticket = connection.execute("""
            SELECT
                ticket_id,
                priority,
                created_at
            FROM tickets
            WHERE ticket_id = ?
        """, (ticket_id,)).fetchone()

        if ticket is None:
            raise ValueError("Ticket not found.")

        sla = connection.execute("""
            SELECT
                response_time_minutes,
                resolution_time_minutes
            FROM sla_policies
            WHERE priority = ?
        """, (ticket["priority"],)).fetchone()

        if sla is None:
            raise ValueError("SLA policy not found for this priority.")

        created_at = datetime.strptime(
            ticket["created_at"],
            "%Y-%m-%d %H:%M:%S"
        )

        response_deadline = created_at + timedelta(
            minutes=sla["response_time_minutes"]
        )

        resolution_deadline = created_at + timedelta(
            minutes=sla["resolution_time_minutes"]
        )

        return {
            "ticket_id": ticket_id,
            "priority": ticket["priority"],
            "created_at": created_at,
            "response_deadline": response_deadline,
            "resolution_deadline": resolution_deadline
        }

    finally:
        connection.close()