from database.db import get_connection


def assign_ticket(ticket_id, agent_id):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        # Check whether the ticket exists
        ticket = cursor.execute("""
            SELECT ticket_id, status
            FROM tickets
            WHERE ticket_id = ?
        """, (ticket_id,)).fetchone()

        if ticket is None:
            raise ValueError("Ticket not found.")

        if ticket["status"] == "Closed":
            raise ValueError("Cannot assign a closed ticket.")

        # Check whether the agent exists and is available
        agent = cursor.execute("""
            SELECT agent_id, agent_name, support_level, is_available
            FROM agents
            WHERE agent_id = ?
        """, (agent_id,)).fetchone()

        if agent is None:
            raise ValueError("Agent not found.")

        if agent["is_available"] != 1:
            raise ValueError("Agent is currently unavailable.")

        # Assign the ticket
        cursor.execute("""
            UPDATE tickets
            SET assigned_agent_id = ?,
                status = 'Assigned',
                updated_at = CURRENT_TIMESTAMP
            WHERE ticket_id = ?
        """, (agent_id, ticket_id))

        # Record the assignment
        cursor.execute("""
            INSERT INTO ticket_assignments (
                ticket_id,
                agent_id,
                support_level
            )
            VALUES (?, ?, ?)
        """, (
            ticket_id,
            agent_id,
            agent["support_level"]
        ))

        # Record ticket history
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
            "Assignment",
            ticket["status"],
            "Assigned",
            agent["agent_name"],
            f"Assigned to {agent['agent_name']} ({agent['support_level']})"
        ))

        connection.commit()

        return {
            "ticket_id": ticket_id,
            "agent_name": agent["agent_name"],
            "support_level": agent["support_level"],
            "status": "Assigned"
        }

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()