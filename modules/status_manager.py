from database.db import get_connection


VALID_STATUSES = {
    "Open",
    "Assigned",
    "In Progress",
    "Pending",
    "Escalated",
    "Resolved",
    "Closed"
}


def update_ticket_status(ticket_id, new_status, performed_by, notes=""):

    if new_status not in VALID_STATUSES:
        raise ValueError("Invalid ticket status.")

    connection = get_connection()

    try:
        cursor = connection.cursor()

        ticket = cursor.execute("""
            SELECT ticket_id, status
            FROM tickets
            WHERE ticket_id = ?
        """, (ticket_id,)).fetchone()

        if ticket is None:
            raise ValueError("Ticket not found.")

        old_status = ticket["status"]

        if old_status == "Closed":
            raise ValueError("Closed tickets cannot be modified.")

        if old_status == new_status:
            raise ValueError("Ticket already has this status.")

        if new_status == "Resolved":
            cursor.execute("""
                UPDATE tickets
                SET status = ?,
                    resolved_at = CURRENT_TIMESTAMP,
                    updated_at = CURRENT_TIMESTAMP
                WHERE ticket_id = ?
            """, (new_status, ticket_id))

        else:
            cursor.execute("""
                UPDATE tickets
                SET status = ?,
                    updated_at = CURRENT_TIMESTAMP
                WHERE ticket_id = ?
            """, (new_status, ticket_id))

        cursor.execute("""
            INSERT INTO ticket_history (
                ticket_id,
                action,
                old_value,
                new_value,
                performed_by,
                notes
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            ticket_id,
            "Status Updated",
            old_status,
            new_status,
            performed_by,
            notes
        ))

        connection.commit()

        return {
            "ticket_id": ticket_id,
            "old_status": old_status,
            "new_status": new_status
        }

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()