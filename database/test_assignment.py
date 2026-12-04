import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from modules.assignment import assign_ticket


try:
    result = assign_ticket(
        ticket_id=1,
        agent_id=1
    )

    print("TICKET ASSIGNMENT SUCCESSFUL!")
    print("Ticket ID:", result["ticket_id"])
    print("Assigned Agent:", result["agent_name"])
    print("Support Level:", result["support_level"])
    print("Current Status:", result["status"])

except Exception as error:
    print("ASSIGNMENT FAILED:", error)