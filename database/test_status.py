import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from modules.status_manager import update_ticket_status

try:
    result = update_ticket_status(
        ticket_id=1,
        new_status="In Progress",
        performed_by="Divya Menon",
        notes="L2 support started investigating the network connectivity issue."
    )

    print("TICKET STATUS UPDATED SUCCESSFULLY!")
    print("Ticket ID:", result["ticket_id"])
    print("Previous Status:", result["old_status"])
    print("New Status:", result["new_status"])

except Exception as error:
    print("STATUS UPDATE FAILED:", error)