"""Day 8: CSV, JSON, and virtual-environment practice.

Run this file from a folder where it is okay to create sample files.
Virtual-environment commands are documented in the module README.
"""

import csv
import json
from pathlib import Path

CSV_PATH = Path("day8_students.csv")
JSON_PATH = Path("day8_students.json")


def write_csv(students):
    fieldnames = ["roll_no", "name", "course"]
    with CSV_PATH.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(students)


def read_csv():
    with CSV_PATH.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def write_json(students):
    with JSON_PATH.open("w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)


def read_json():
    with JSON_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


def main():
    students = [
        {"roll_no": "101", "name": "Deep", "course": "MCA"},
        {"roll_no": "102", "name": "Riya", "course": "BCA"},
    ]

    write_csv(students)
    print("CSV records:", read_csv())

    write_json(students)
    print("JSON records:", read_json())


if __name__ == "__main__":
    main()
