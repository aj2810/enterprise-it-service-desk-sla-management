import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from modules.escalation import escalate_ticket


try:
    result = escalate_ticket(
        ticket_id=1,
        reason="L1 troubleshooting unsuccessful. Requires advanced network investigation."
    )

    print("TICKET ESCALATED SUCCESSFULLY!")
    print("Ticket ID:", result["ticket_id"])
    print("Previous Level:", result["previous_level"])
    print("New Level:", result["new_level"])
    print("Assigned Agent:", result["assigned_agent"])
    print("Current Status:", result["status"])

except Exception as error:
    print("ESCALATION FAILED:", error)