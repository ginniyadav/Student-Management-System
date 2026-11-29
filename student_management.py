
# Student Marks Management System
# Created by: Garima Yadav

students = []
# Function to calculate grade
def calculate_grade(percentage):

    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"


# Function to add student
def add_student():

    print("\n--- Add Student ---")

    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    # Check duplicate roll number
    for student in students:
        if student[1] == roll:
            print("Roll number already exists!")
            return

    python = int(input("Enter Python marks: "))
    maths = int(input("Enter Maths marks: "))
    physics = int(input("Enter Physics marks: "))

    if (python < 0 or python > 100 or
        maths < 0 or maths > 100 or
        physics < 0 or physics > 100):

        print("Marks must be between 0 and 100!")
        return

    total = python + maths + physics
    percentage = total / 3
    grade = calculate_grade(percentage)

    student = [name, roll, python, maths,
               physics, total, percentage, grade]

    students.append(student)

    print("Student added successfully!")


# Function to view students
def view_students():

    print("\n--- Student Records ---")

    if len(students) == 0:
        print("No records found.")
        return

    for student in students:

        print("\nName:", student[0])
        print("Roll Number:", student[1])
        print("Python:", student[2])
        print("Maths:", student[3])
        print("Physics:", student[4])
        print("Total:", student[5], "/ 300")
        print("Percentage:", round(student[6], 2), "%")
        print("Grade:", student[7])


# Function to search student
def search_student():

    roll = input("Enter roll number: ")
    found = False

    for student in students:

        if student[1] == roll:

            print("\nStudent Found!")
            print("Name:", student[0])
            print("Roll Number:", student[1])
            print("Total Marks:", student[5])
            print("Percentage:", round(student[6], 2), "%")
            print("Grade:", student[7])

            found = True
            break

    if found == False:
        print("Student not found!")


# Function to update marks
def update_student():

    roll = input("Enter roll number: ")

    for student in students:

        if student[1] == roll:

            print("Enter new marks:")

            python = int(input("Python: "))
            maths = int(input("Maths: "))
            physics = int(input("Physics: "))

            if (python < 0 or python > 100 or
                maths < 0 or maths > 100 or
                physics < 0 or physics > 100):

                print("Invalid marks!")
                return

            student[2] = python
            student[3] = maths
            student[4] = physics

            student[5] = python + maths + physics
            student[6] = student[5] / 3
            student[7] = calculate_grade(student[6])

            print("Marks updated successfully!")
            return

    print("Student not found!")


# Function to delete student
def delete_student():

    roll = input("Enter roll number: ")

    for student in students:

        if student[1] == roll:

            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found!")


# Main menu
while True:

    print("\n================================")
    print(" STUDENT MARKS MANAGEMENT SYSTEM")
    print("================================")

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student Marks")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice! Please try again.")
