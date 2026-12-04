import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from modules.sla_manager import calculate_sla


try:
    result = calculate_sla(ticket_id=1)

    print("SLA CALCULATION SUCCESSFUL!")
    print("Ticket ID:", result["ticket_id"])
    print("Priority:", result["priority"])
    print("Created At:", result["created_at"])
    print("Response Deadline:", result["response_deadline"])
    print("Resolution Deadline:", result["resolution_deadline"])

except Exception as error:
    print("SLA CALCULATION FAILED:", error)