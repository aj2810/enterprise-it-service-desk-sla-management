import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from database.db import get_connection


def seed_employees(connection):
    employees = [
        ("Rahul Sharma", "rahul.sharma@company.com", "Finance", "Mumbai"),
        ("Priya Patel", "priya.patel@company.com", "Human Resources", "Pune"),
        ("Amit Verma", "amit.verma@company.com", "Sales", "Bengaluru"),
        ("Sneha Kulkarni", "sneha.kulkarni@company.com", "Operations", "Mumbai"),
        ("Rohan Mehta", "rohan.mehta@company.com", "Marketing", "Delhi"),
        ("Neha Joshi", "neha.joshi@company.com", "Finance", "Pune"),
        ("Karan Shah", "karan.shah@company.com", "IT", "Mumbai"),
        ("Pooja Desai", "pooja.desai@company.com", "Sales", "Hyderabad"),
        ("Vikram Singh", "vikram.singh@company.com", "Operations", "Delhi"),
        ("Ananya Rao", "ananya.rao@company.com", "Human Resources", "Bengaluru")
    ]

    connection.executemany("""
        INSERT OR IGNORE INTO employees
        (employee_name, email, department, location)
        VALUES (?, ?, ?, ?)
    """, employees)


def seed_agents(connection):
    agents = [
        ("Arjun Nair", "arjun.nair@company.com", "L1", "Hardware"),
        ("Meera Iyer", "meera.iyer@company.com", "L1", "Software"),
        ("Sahil Gupta", "sahil.gupta@company.com", "L1", "Network"),
        ("Divya Menon", "divya.menon@company.com", "L2", "Database"),
        ("Aditya Rao", "aditya.rao@company.com", "L2", "Cloud"),
        ("Kavita Shah", "kavita.shah@company.com", "L2", "Security"),
        ("Nikhil Das", "nikhil.das@company.com", "L3", "Infrastructure"),
        ("Ishita Roy", "ishita.roy@company.com", "L3", "System Administration")
    ]

    connection.executemany("""
        INSERT OR IGNORE INTO agents
        (agent_name, email, support_level, specialization)
        VALUES (?, ?, ?, ?)
    """, agents)

def seed_sla_policies(connection):
    policies = [
        ("P1", 15, 240),
        ("P2", 30, 480),
        ("P3", 240, 1440),
        ("P4", 480, 4320)
    ]

    connection.executemany("""
        INSERT OR IGNORE INTO sla_policies
        (priority, response_time_minutes, resolution_time_minutes)
        VALUES (?, ?, ?)
    """, policies)
    
def seed_database():
    connection = get_connection()

    try:
        seed_employees(connection)
        seed_agents(connection)
        seed_sla_policies(connection)
        connection.commit()

        print("Sample employees and support agents added successfully!")

    except Exception as error:
        connection.rollback()
        print(f"Error adding sample data: {error}")
        raise

    finally:
        connection.close()


if __name__ == "__main__":
    seed_database()