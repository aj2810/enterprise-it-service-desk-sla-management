from database.db import get_connection


def escalate_ticket(ticket_id, reason):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        # Get the current ticket and assigned agent
        ticket = cursor.execute("""
            SELECT ticket_id, status, assigned_agent_id
            FROM tickets
            WHERE ticket_id = ?
        """, (ticket_id,)).fetchone()

        if ticket is None:
            raise ValueError("Ticket not found.")

        if ticket["status"] in ("Resolved", "Closed"):
            raise ValueError("Cannot escalate a resolved or closed ticket.")

        if ticket["assigned_agent_id"] is None:
            raise ValueError("Ticket must be assigned before escalation.")

        # Get the current agent's support level
        agent = cursor.execute("""
            SELECT agent_id, agent_name, support_level
            FROM agents
            WHERE agent_id = ?
        """, (ticket["assigned_agent_id"],)).fetchone()

        if agent is None:
            raise ValueError("Assigned agent not found.")

        # Determine the next support level
        escalation_levels = {
            "L1": "L2",
            "L2": "L3"
        }

        current_level = agent["support_level"]
        next_level = escalation_levels.get(current_level)

        if next_level is None:
            raise ValueError("Ticket is already at the highest support level (L3).")

        # Find an available agent at the next level
        next_agent = cursor.execute("""
            SELECT agent_id, agent_name, support_level
            FROM agents
            WHERE support_level = ?
              AND is_available = 1
            ORDER BY agent_id
            LIMIT 1
        """, (next_level,)).fetchone()

        if next_agent is None:
            raise ValueError(f"No available {next_level} support agent found.")

        # Close the previous assignment
        cursor.execute("""
            UPDATE ticket_assignments
            SET unassigned_at = CURRENT_TIMESTAMP
            WHERE ticket_id = ?
              AND unassigned_at IS NULL
        """, (ticket_id,))

        # Assign the ticket to the next support level
        cursor.execute("""
            UPDATE tickets
            SET assigned_agent_id = ?,
                status = 'Escalated',
                updated_at = CURRENT_TIMESTAMP
            WHERE ticket_id = ?
        """, (next_agent["agent_id"], ticket_id))

        # Record the new assignment
        cursor.execute("""
            INSERT INTO ticket_assignments (
                ticket_id,
                agent_id,
                support_level,
                escalation_reason
            )
            VALUES (?, ?, ?, ?)
        """, (
            ticket_id,
            next_agent["agent_id"],
            next_level,
            reason
        ))

        # Record escalation in ticket history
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
            "Escalation",
            current_level,
            next_level,
            next_agent["agent_name"],
            reason
        ))

        connection.commit()

        return {
            "ticket_id": ticket_id,
            "previous_level": current_level,
            "new_level": next_level,
            "assigned_agent": next_agent["agent_name"],
            "status": "Escalated"
        }

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()