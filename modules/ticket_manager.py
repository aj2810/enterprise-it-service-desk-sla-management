from database.db import get_connection


def create_ticket(
    employee_id,
    subject,
    description,
    ticket_type,
    category,
    priority="P3"
):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO tickets (
                employee_id,
                subject,
                description,
                ticket_type,
                category,
                priority,
                status
            )
            VALUES (?, ?, ?, ?, ?, ?, 'Open')
        """, (
            employee_id,
            subject,
            description,
            ticket_type,
            category,
            priority
        ))

        ticket_id = cursor.lastrowid

        cursor.execute("""
            INSERT INTO ticket_history (
                ticket_id,
                action,
                new_value,
                performed_by,
                notes
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            ticket_id,
            "Ticket Created",
            "Open",
            "System",
            "Ticket successfully registered"
        ))

        connection.commit()

        return ticket_id

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_all_tickets():
    connection = get_connection()

    try:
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
            JOIN employees e
                ON t.employee_id = e.employee_id
            ORDER BY t.created_at DESC
        """).fetchall()

        return [dict(ticket) for ticket in tickets]

    finally:
        connection.close()