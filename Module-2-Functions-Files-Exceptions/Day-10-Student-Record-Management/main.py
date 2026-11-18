"""Command-line interface for the Student Record Management System."""

from student_manager import (
    add_student,
    delete_student,
    export_to_csv,
    find_student,
    list_students,
    load_students,
    update_student,
)


def display_students(students):
    if not students:
        print("\nNo student records found.")
        return

    print("\n" + "-" * 68)
    print(f"{'Roll No':<12}{'Name':<22}{'Age':<8}{'Course':<20}")
    print("-" * 68)
    for student in students:
        print(
            f"{student['roll_no']:<12}"
            f"{student['name']:<22}"
            f"{student['age']:<8}"
            f"{student['course']:<20}"
        )
    print("-" * 68)


def read_required_text(prompt):
    value = input(prompt).strip()
    if not value:
        raise ValueError("This field cannot be empty.")
    return value


def read_age(prompt):
    try:
        age = int(input(prompt))
    except ValueError as error:
        raise ValueError("Age must be a whole number.") from error
    if age <= 0:
        raise ValueError("Age must be greater than zero.")
    return age


def main():
    try:
        students = load_students()
    except (OSError, ValueError) as error:
        print("Could not load student records:", error)
        return

    while True:
        print(
            "\n========== STUDENT RECORD MANAGEMENT SYSTEM ==========\n"
            "1. Add Student\n"
            "2. View All Students\n"
            "3. Search Student\n"
            "4. Update Student\n"
            "5. Delete Student\n"
            "6. Export Records to CSV\n"
            "7. Exit"
        )

        try:
            choice = input("Enter your choice (1-7): ").strip()

            if choice == "1":
                roll_no = read_required_text("Roll number: ")
                name = read_required_text("Student name: ")
                age = read_age("Age: ")
                course = read_required_text("Course: ")
                student = add_student(students, roll_no, name, age, course)
                print("Student added:", student)

            elif choice == "2":
                display_students(list_students(students))

            elif choice == "3":
                roll_no = read_required_text("Enter roll number to search: ")
                student = find_student(students, roll_no)
                if student:
                    display_students([student])
                else:
                    print("Student not found.")

            elif choice == "4":
                roll_no = read_required_text("Enter roll number to update: ")
                current = find_student(students, roll_no)
                if current is None:
                    print("Student not found.")
                    continue

                print("Leave a field blank to keep its current value.")
                new_name = input(f"Name [{current['name']}]: ").strip()
                new_age_text = input(f"Age [{current['age']}]: ").strip()
                new_course = input(f"Course [{current['course']}]: ").strip()

                new_age = None
                if new_age_text:
                    try:
                        new_age = int(new_age_text)
                    except ValueError as error:
                        raise ValueError("Age must be a whole number.") from error

                updated = update_student(
                    students,
                    roll_no,
                    name=new_name or None,
                    age=new_age,
                    course=new_course or None,
                )
                print("Student updated:", updated)

            elif choice == "5":
                roll_no = read_required_text("Enter roll number to delete: ")
                confirmation = input(f"Delete student {roll_no}? (y/n): ").strip().lower()
                if confirmation == "y":
                    deleted = delete_student(students, roll_no)
                    print("Deleted:", deleted)
                else:
                    print("Delete cancelled.")

            elif choice == "6":
                csv_path = export_to_csv(students)
                print(f"CSV exported to: {csv_path}")

            elif choice == "7":
                print("Thank you for using the Student Record Management System.")
                break

            else:
                print("Invalid choice. Please enter a number from 1 to 7.")

        except ValueError as error:
            print("Input/operation error:", error)
        except OSError as error:
            print("File error:", error)
        except (EOFError, KeyboardInterrupt):
            print("\nInput interrupted. Exiting.")
            break


if __name__ == "__main__":
    main()
