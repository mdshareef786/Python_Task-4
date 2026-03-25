# Mini Project 9: Course Enrollment System
# Concepts: List + Dictionary
# Manage student enrollments.
# Requirements:
# Add student with course list
# Update courses
# Display student details

# -- Stored students
students = {}

# -- Add student
def add_student(students, student_id, name, courses):
    if student_id in students:
        print("="*55)
        print(f"  Student ID '{student_id}' already exists.")
        print("="*55)
    else:
        students[student_id] = {
            "name"   : name,
            "courses": list(courses)
        }
        print("="*55)
        print(f"  Student '{name}' enrolled successfully.")
        print(f"  Courses : {', '.join(courses)}")
        print("="*55)
    return students


# -- Add course to student
def add_course(students, student_id, course):
    if student_id not in students:
        print("="*55)
        print("  Student not found.")
        print("="*55)
    elif course in students[student_id]["courses"]:
        print("="*55)
        print(f"  '{course}' already enrolled.")
        print("="*55)
    else:
        students[student_id]["courses"].append(course)
        print("="*55)
        print(f"  '{course}' added successfully.")
        print("="*55)
    return students


# -- Remove course from student
def remove_course(students, student_id, course):
    if student_id not in students:
        print("="*55)
        print("  Student not found.")
        print("="*55)
    elif course not in students[student_id]["courses"]:
        print("="*55)
        print(f"  '{course}' not found in enrolled courses.")
        print("="*55)
    elif len(students[student_id]["courses"]) == 1:
        print("="*55)
        print("  Cannot remove. Student must have at least 1 course.")
        print("="*55)
    else:
        students[student_id]["courses"].remove(course)
        print("="*55)
        print(f"  '{course}' removed successfully.")
        print("="*55)
    return students


# -- Update student name
def update_name(students, student_id, new_name):
    if student_id not in students:
        print("="*55)
        print("  Student not found.")
        print("="*55)
    else:
        old_name = students[student_id]["name"]
        students[student_id]["name"] = new_name
        print("="*55)
        print(f"  Name updated from '{old_name}' to '{new_name}'.")
        print("="*55)
    return students


# -- Display student details
def display_student(students, student_id):
    if student_id not in students:
        print("="*55)
        print("  Student not found.")
        print("="*55)
    else:
        student = students[student_id]
        courses = student["courses"]
        print("\n" + "="*55)
        print(f"{'STUDENT DETAILS':^55}")
        print("="*55)
        print(f"  Student ID     : {student_id}")
        print(f"  Name           : {student['name']}")
        print(f"  Total Courses  : {len(courses)}")
        print("-"*55)
        print(f"  {'#':<5} {'Course Name':<30}")
        print("-"*55)
        for index, course in enumerate(courses, start=1):
            print(f"  {index:<5} {course:<30}")
        print("="*55)


# -- Display all students
def display_all_students(students):
    if not students:
        print("="*55)
        print("  No students found.")
        print("="*55)
    else:
        print("\n" + "="*65)
        print(f"{'ALL STUDENTS':^65}")
        print("="*65)
        print(f"  {'ID':<10} {'Name':<20} {'Courses':<30}")
        print("-"*65)
        for student_id, details in students.items():
            courses = ", ".join(details["courses"])
            # -- wrap courses if too long
            if len(courses) > 28:
                courses = courses[:25] + "..."
            print(f"  {student_id:<10} {details['name']:<20} {courses:<30}")
        print("="*65)


# -- Search student by name
def search_student(students, name):
    found = False
    print("\n" + "="*55)
    print(f"  Search Results for '{name}'")
    print("="*55)
    for student_id, details in students.items():
        if name.lower() in details["name"].lower():
            print(f"  ID     : {student_id}")
            print(f"  Name   : {details['name']}")
            print(f"  Courses: {', '.join(details['courses'])}")
            print("-"*55)
            found = True
    if not found:
        print(f"  No student found with name '{name}'.")
    print("="*55)



if __name__ == "__main__":
    running = True

    
    add_student(students, "S001", "Sarvagna",  ["Python", "Django",     "SQL"])
    add_student(students, "S002", "Bhargavi", ["Java",   "Spring",     "MySQL"])
    add_student(students, "S003", "Asifa", ["C++",    "Data Struct", "Algorithms"])

    while running:
        print("\n" + "="*55)
        print(f"{'COURSE ENROLLMENT SYSTEM':^55}")
        print("="*55)
        print("   1. Add Student")
        print("   2. Add Course to Student")
        print("   3. Remove Course from Student")
        print("   4. Update Student Name")
        print("   5. Display Student Details")
        print("   6. Display All Students")
        print("   7. Search Student")
        print("   8. Exit")
        print("="*55)
        choice = input("   Select an option: ")

        if choice == "1":
            student_id = input("   Enter student ID   : ")
            name       = input("   Enter name         : ")
            courses    = input("   Enter courses (comma separated) : ").split(",")
            courses    = [c.strip() for c in courses]   
            add_student(students, student_id, name, courses)

        elif choice == "2":
            student_id = input("   Enter student ID : ")
            course     = input("   Enter course     : ")
            add_course(students, student_id, course)

        elif choice == "3":
            student_id = input("   Enter student ID : ")
            course     = input("   Enter course     : ")
            remove_course(students, student_id, course)

        elif choice == "4":
            student_id = input("   Enter student ID : ")
            new_name   = input("   Enter new name   : ")
            update_name(students, student_id, new_name)

        elif choice == "5":
            student_id = input("   Enter student ID : ")
            display_student(students, student_id)

        elif choice == "6":
            display_all_students(students)

        elif choice == "7":
            name = input("   Enter student name to search : ")
            search_student(students, name)

        elif choice == "8":
            print("="*55)
            print("  Thank you for using Enrollment System!")
            print("="*55)
            running = False

        else:
            print("="*55)
            print("  Invalid option. Choose 1 to 8.")
            print("="*55)
