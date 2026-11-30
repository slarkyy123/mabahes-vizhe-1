students = []


# Calculate weighted GPA
def calculate_gpa(grades):
    total_score = 0
    total_units = 0

    for grade, unit in grades:
        total_score += grade * unit
        total_units += unit

    return total_score / total_units


# Add a new student
def add_student():
    first_name = input("Enter first name: ")
    last_name = input("Enter last name: ")

    grades = []

    number_of_courses = int(input("Number of courses: "))

    for i in range(number_of_courses):
        print(f"\nCourse {i + 1}")

        grade = float(input("Enter grade: "))
        unit = int(input("Enter course units: "))

        if not 0 <= grade <= 20 or unit <= 0:
            print("Invalid grade or unit!")
            return

        grades.append((grade, unit))

    gpa = calculate_gpa(grades)

    student = {
        "first_name": first_name,
        "last_name": last_name,
        "grades": grades,
        "gpa": gpa
    }

    students.append(student)

    print("\nStudent added successfully!")
    print(f"GPA: {gpa:.2f}")


# Display all students
def show_students():
    if not students:
        print("No students found!")
        return

    for student in students:
        print(
            f"{student['first_name']} "
            f"{student['last_name']} - "
            f"GPA: {student['gpa']:.2f}"
        )


# Sort students by GPA
def sort_students():
    sorted_students = sorted(
        students,
        key=lambda student: student["gpa"],
        reverse=True
    )

    print("\nStudents sorted by GPA:")

    for student in sorted_students:
        print(
            f"{student['last_name']} - "
            f"{student['gpa']:.2f}"
        )


# Show highest and lowest GPA
def show_highest_lowest():
    if not students:
        print("No students found!")
        return

    highest = max(students, key=lambda s: s["gpa"])
    lowest = min(students, key=lambda s: s["gpa"])

    print("\nHighest GPA:")
    print(
        highest["first_name"],
        highest["last_name"],
        highest["gpa"]
    )

    print("\nLowest GPA:")
    print(
        lowest["first_name"],
        lowest["last_name"],
        lowest["gpa"]
    )


# Show probation students
def show_probation_students():
    probation_students = [
        student for student in students
        if student["gpa"] < 12
    ]

    if not probation_students:
        print("No probation students!")
        return

    print("\nProbation Students:")

    for student in probation_students:
        print(
            f"{student['first_name']} "
            f"{student['last_name']} - "
            f"GPA: {student['gpa']:.2f}"
        )


# Main menu
while True:

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. Show All Students")
    print("3. Sort Students by GPA")
    print("4. Show Highest and Lowest GPA")
    print("5. Show Probation Students")
    print("6. Exit")

    choice = input("\nChoose an option: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        show_students()

    elif choice == "3":
        sort_students()

    elif choice == "4":
        show_highest_lowest()

    elif choice == "5":
        show_probation_students()

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")