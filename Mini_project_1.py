# Mini Project 1: Employee Management System
# Concepts: Dictionary, List, Functions
# Build a system to manage employees.
# Requirements:
# -- Store multiple employees (list of dictionaries)
# -- Each employee: name, age, role, salary
# -- Add new employee
# -- Update employee details
# -- Delete employee
# -- Display all employees


employees = {}

# -- Add employee
def add_employee(employees, employee_id, name, role, salary):
    if employee_id in employees:
        print(f"Employee ID {employee_id} already exists.")
    else:
        employees[employee_id] = {"name": name, "role": role, "salary": salary}
        print(f"Employee {name} added successfully.")
    return employees


# -- Update employee details
def update_employee(employees, employee_id, name=None, role=None, salary=None):
    if employee_id not in employees:
        print(f"Employee ID {employee_id} not found.")
    else:
        if name:
            employees[employee_id]["name"] = name
        if role:
            employees[employee_id]["role"] = role
        if salary:
            employees[employee_id]["salary"] = salary
        print(f"Employee ID {employee_id} updated successfully.")
    return employees


# -- Delete employee
def delete_employee(employees, employee_id):
    if employee_id not in employees:
        print(f"Employee ID {employee_id} not found.")
    else:
        removed = employees.pop(employee_id)
        print(f"Employee '{removed['name']}' (ID: {employee_id}) deleted successfully.")
    return employees


# -- Display all employees
def display_employees(employees):
    if not employees:
        print("No employee records found.")
    else:
        print(f"\n{'ID':<10} {'Name':<20} {'Role':<20} {'Salary':<10}")
        print("-" * 60)
        for emp_id, details in employees.items():
            print(f"{emp_id:<10} {details['name']:<20} {details['role']:<20} {details['salary']:<10}")
        print()


# -- Example usage
add_employee(employees, 101, "Mahesh Babu",   "Engineer", 70000)
add_employee(employees, 102, "Allu Arjun",     "Designer", 65000)
add_employee(employees, 103, "Vijay Thalapathy", "Manager",  80000)
add_employee(employees, 104, "Virat", "Senior Manager",  800000)

display_employees(employees)

# Duplicate test
add_employee(employees, 101, "Ram Charan",   "Analyst",  60000)  

display_employees(employees)

# Updating employee details
update_employee(employees, 102, role="Senior Designer", salary=75000)
display_employees(employees)

delete_employee(employees, 103)

# Non-existent ID test
delete_employee(employees, 999)  
display_employees(employees)
