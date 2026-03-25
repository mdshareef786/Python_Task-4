#  Mini Project 2: Student Report Card
# Concepts: Dictionary, Functions, Formatting
# Create a report system.
# Requirements:
# Store student name and marks (3 subjects)
# Calculate total and average
# Print formatted report card
# Display grade based on average

students = {}

# -- Add student
def add_student(students, student_id, name, math, science, english):
    if student_id in students:
        print(f"Student ID {student_id} already exists.")
    else:
        students[student_id] = {
            "name"    : name,
            "marks"   : {
                "Math"    : math,
                "Science" : science,
                "English" : english
            }
        }
        print(f"Student '{name}' added successfully.")
    return students


# -- Calculate total and average
def calculate(students, student_id):
    marks   = students[student_id]["marks"]
    total   = sum(marks.values())
    average = total / len(marks)
    return total, average


# -- Determine grade
def get_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


# -- Print formatted report card
def print_report(students, student_id):
    if student_id not in students:
        print(f"Student ID {student_id} not found.")
        return

    student         = students[student_id]
    name            = student["name"]
    marks           = student["marks"]
    total, average  = calculate(students, student_id)
    grade           = get_grade(average)

    print("=" * 40)
    print(f"       STUDENT REPORT CARD")
    print("=" * 40)
    print(f"  ID       : {student_id}")
    print(f"  Name     : {name}")
    print("-" * 40)
    print(f"  {'Subject':<15} {'Marks':>10}")
    print("-" * 40)
    for subject, mark in marks.items():
        print(f"  {subject:<15} {mark:>10}")
    print("-" * 40)
    print(f"  {'Total':<15} {total:>10}")
    print(f"  {'Average':<15} {average:>10.2f}")
    print(f"  {'Grade':<15} {grade:>10}")
    print("=" * 40)


# -- Display all students
def display_all(students):
    if not students:
        print("No student records found.")
        return

    print("\n" + "=" * 65)
    print(f"  {'ID':<8} {'Name':<20} {'Total':<10} {'Average':<12} {'Grade'}")
    print("=" * 65)
    for student_id in students:
        total, average  = calculate(students, student_id)
        grade           = get_grade(average)
        name            = students[student_id]["name"]
        print(f"  {student_id:<8} {name:<20} {total:<10} {average:<12.2f} {grade}")
    print("=" * 65 + "\n")


# -- Adding students
add_student(students, 1, "Vijay Devarakonda", 92, 68, 85)
add_student(students, 2, "Dq Salman", 100, 90, 92)
add_student(students, 3, "Rashmika Mandana", 55, 48, 60)
add_student(students, 4, "Sai Pallavi", 80, 85, 78)
add_student(students, 5, "Viswaksen", 40, 35, 45)

# -- Individual report cards
print_report(students, 1)
print_report(students, 3)

# -- All students summary
display_all(students)