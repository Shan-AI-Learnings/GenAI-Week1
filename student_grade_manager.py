# ==================================================
# STUDENT GRADE MANAGER
# ==================================================


# STEP 1: Get student name and marks

def get_student_details():

    # Get student name
    while True:

        name = input("Enter student name: ").strip()

        if name:
            break

        else:
            print("Error: Student name cannot be empty.")

    # Get student marks
    while True:

        try:

            marks = float(input("Enter student marks: "))

            if 0 <= marks <= 100:
                break

            else:
                print("Error: Marks must be between 0 and 100.")

        except ValueError:

            print("Error: Please enter a valid number.")

    return name, marks


# STEP 2: Calculate student grade

def calculate_grade(marks):

    if 90 <= marks <= 100:
        return "Grade A"

    elif 80 <= marks < 90:
        return "Grade B"

    elif 70 <= marks < 80:
        return "Grade C"

    elif 60 <= marks < 70:
        return "Grade D"

    else:
        return "Grade E"


# STEP 3: Store multiple student records

def manage_students():

    students = []

    # Get total number of students
    while True:

        try:

            total_students = int(
                input("Enter total number of students: ")
            )

            if total_students > 0:
                break

            else:
                print("Error: Enter at least one student.")

        except ValueError:

            print("Error: Please enter a valid whole number.")

    # Collect student details
    for i in range(total_students):

        print(f"\nEnter details for Student {i + 1}")
        print("-" * 40)

        name, marks = get_student_details()

        grade = calculate_grade(marks)

        # Store student details in dictionary
        student = {
            "name": name,
            "marks": marks,
            "grade": grade
        }

        # Add student dictionary to list
        students.append(student)

    return students


# STEP 4: Display student records and performance summary

def display_students(students):

    print("\n")
    print("=" * 65)
    print("                 STUDENT GRADE REPORT")
    print("=" * 65)

    # Define column widths
    name_width = 25
    marks_width = 15
    grade_width = 15

    # Display table headings without column dividers
    print(
        f"{'Student Name':<{name_width}}  "
        f"{'Marks':<{marks_width}}  "
        f"{'Grade':<{grade_width}}"
    )

    # Display student records without row or column dividers
    for student in students:

        print(
            f"{student['name']:<{name_width}}  "
            f"{student['marks']:<{marks_width}.2f}  "
            f"{student['grade']:<{grade_width}}"
        )

    print("=" * 65)

    # Calculate performance summary
    marks_list = [student['marks'] for student in students]

    highest_marks = max(marks_list)
    lowest_marks = min(marks_list)
    average_marks = sum(marks_list) / len(marks_list)

    # Display performance summary
    print("\nSTUDENT PERFORMANCE SUMMARY")
    print("-" * 40)

    print(f"Highest Marks : {highest_marks:.2f}")
    print(f"Lowest Marks  : {lowest_marks:.2f}")
    print(f"Average Marks : {average_marks:.2f}")

    print("-" * 40)


# ==================================================
# MAIN PROGRAM
# ==================================================

student_records = manage_students()

display_students(student_records)

# ==================================================
# END OF STUDENT GRADE MANAGER
# ==================================================