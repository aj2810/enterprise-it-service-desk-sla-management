from database.db import get_connection


def get_ticket_history(ticket_id):

    connection = get_connection()

    try:
        history = connection.execute("""
            SELECT
                history_id,
                ticket_id,
                action,
                old_value,
                new_value,
                performed_by,
                notes,
                created_at
            FROM ticket_history
            WHERE ticket_id = ?
            ORDER BY created_at DESC
        """, (ticket_id,)).fetchall()

        return [dict(row) for row in history]

    finally:
        connection.close()