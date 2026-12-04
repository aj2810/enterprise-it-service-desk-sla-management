import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from modules.ticket_manager import create_ticket, get_all_tickets


# Create a test ticket for employee ID 1
ticket_id = create_ticket(
    employee_id=1,
    subject="Unable to connect to office Wi-Fi",
    description="Employee is unable to connect to the office wireless network.",
    ticket_type="Incident",
    category="Network",
    priority="P2"
)

print("Ticket created successfully!")
print("Generated Ticket ID:", ticket_id)


# Retrieve all tickets
tickets = get_all_tickets()

print("\nTICKET RECORDS:")
for ticket in tickets:
    print(ticket)