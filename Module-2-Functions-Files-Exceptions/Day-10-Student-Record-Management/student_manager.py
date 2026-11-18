"""Business logic and JSON/CSV storage for the Student Record Management System."""

import csv
import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("students.json")
CSV_FILE = Path(__file__).with_name("students.csv")
FIELDS = ["roll_no", "name", "age", "course"]


def load_students():
    """Load records from JSON. Return an empty list if no data file exists."""
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError("The students.json file contains invalid JSON.") from error

    if not isinstance(data, list):
        raise ValueError("Student data must be a JSON list.")

    for record in data:
        if not isinstance(record, dict) or not all(field in record for field in FIELDS):
            raise ValueError("A student record is missing required fields.")

    return data


def save_students(students):
    """Persist the complete list of student records to JSON."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(students, file, indent=4, ensure_ascii=False)


def add_student(students, roll_no, name, age, course):
    roll_no = str(roll_no).strip()
    name = str(name).strip()
    course = str(course).strip()

    if not roll_no or not name or not course:
        raise ValueError("Roll number, name, and course are required.")
    if isinstance(age, bool) or not isinstance(age, int) or age <= 0:
        raise ValueError("Age must be a positive whole number.")
    if find_student(students, roll_no) is not None:
        raise ValueError(f"Roll number {roll_no} already exists.")

    student = {
        "roll_no": roll_no,
        "name": name,
        "age": age,
        "course": course,
    }
    students.append(student)
    save_students(students)
    return student


def list_students(students):
    return list(students)


def find_student(students, roll_no):
    roll_no = str(roll_no).strip()
    for student in students:
        if student["roll_no"] == roll_no:
            return student
    return None


def update_student(students, roll_no, name=None, age=None, course=None):
    student = find_student(students, roll_no)
    if student is None:
        raise ValueError(f"No student found with roll number {roll_no}.")

    if name is not None:
        name = name.strip()
        if not name:
            raise ValueError("Name cannot be empty.")
        student["name"] = name

    if age is not None:
        if isinstance(age, bool) or not isinstance(age, int) or age <= 0:
            raise ValueError("Age must be a positive whole number.")
        student["age"] = age

    if course is not None:
        course = course.strip()
        if not course:
            raise ValueError("Course cannot be empty.")
        student["course"] = course

    save_students(students)
    return student


def delete_student(students, roll_no):
    student = find_student(students, roll_no)
    if student is None:
        raise ValueError(f"No student found with roll number {roll_no}.")
    students.remove(student)
    save_students(students)
    return student


def export_to_csv(students):
    with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(students)
    return CSV_FILE
