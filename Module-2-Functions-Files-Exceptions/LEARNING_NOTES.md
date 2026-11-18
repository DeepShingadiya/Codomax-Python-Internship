# Module 2 – Functions, Files & Exception Handling

## 1. Python functions

A function is a reusable block of code that performs a defined task. Functions make programs easier to organize, test, reuse, and maintain.

### Define and call a function

```python
def greet():
    print("Welcome to Python")

greet()
```

`def` begins a function definition. The indented statements form its body. A function runs when it is called.

### Parameters and arguments

A parameter is a name in the function definition. An argument is the value supplied when the function is called.

```python
def greet_person(name):
    print("Hello", name)

greet_person("Deep")
```

### Common argument styles

- Positional: values are matched by position.
- Keyword: values are supplied by parameter name.
- Default: a parameter has a default value.
- Variable positional: `*args` collects extra positional arguments into a tuple.
- Variable keyword: `**kwargs` collects extra keyword arguments into a dictionary.

```python
def describe(name, course="MCA"):
    print(name, course)

describe("Deep")
describe(name="Deep", course="Python")
```

### Return values

`return` sends a value back to the caller and ends that function call.

```python
def add(a, b):
    return a + b

answer = add(10, 20)
```

If a function has no explicit `return`, it returns `None`.

### Lambda functions

A lambda expression creates a small anonymous function with one expression.

```python
square = lambda number: number ** 2
print(square(5))
```

Use a normal `def` function when logic is longer or needs documentation.

### List comprehensions

A list comprehension builds a list from an iterable.

```python
squares = [number ** 2 for number in range(1, 6)]
evens = [number for number in range(1, 11) if number % 2 == 0]
```

General form: `[expression for item in iterable if condition]`. The condition is optional.

## 2. File handling

File handling allows a program to store information beyond one run of the program.

### `open()` and file modes

`open(path, mode, encoding="utf-8")` opens a file.

- `r`: read an existing file.
- `w`: write; creates a file or replaces its contents.
- `a`: append; creates a file if it does not exist.
- `x`: create a new file; fails if it already exists.
- `b`: binary mode modifier.
- `t`: text mode modifier (default).

### Read and write methods

- `write(text)` writes text.
- `read()` reads all remaining text.
- `readline()` reads one line.
- Iterating over a file reads it line by line.

Prefer `with open(...) as file:` because it closes the file automatically, including when an exception occurs.

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Python file handling\n")

with open("notes.txt", "r", encoding="utf-8") as file:
    print(file.read())
```

## 3. CSV files

CSV means Comma-Separated Values. It is useful for tabular data and spreadsheet exchange.

Python's built-in `csv` module provides:

- `csv.reader()` for reading rows.
- `csv.writer()` for writing rows.
- `csv.DictReader()` for reading rows as dictionaries.
- `csv.DictWriter()` for writing dictionaries.

When opening a CSV file for writing on Windows, use `newline=""` to avoid extra blank lines.

```python
import csv

rows = [
    {"roll_no": "101", "name": "Deep", "course": "MCA"},
    {"roll_no": "102", "name": "Riya", "course": "BCA"},
]

with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["roll_no", "name", "course"])
    writer.writeheader()
    writer.writerows(rows)
```

## 4. JSON files

JSON means JavaScript Object Notation. It represents structured data using objects, arrays, strings, numbers, booleans, and null.

Python's built-in `json` module provides:

- `json.dump(data, file)` to write JSON to a file.
- `json.load(file)` to read JSON from a file.
- `json.dumps(data)` to convert Python data to a JSON string.
- `json.loads(text)` to parse a JSON string.

```python
import json

student = {"roll_no": "101", "name": "Deep", "course": "MCA"}

with open("student.json", "w", encoding="utf-8") as file:
    json.dump(student, file, indent=4)

with open("student.json", "r", encoding="utf-8") as file:
    loaded_student = json.load(file)
```

CSV is convenient for rows and columns. JSON is convenient for structured records and nested data.

## 5. Virtual environments

A virtual environment is an isolated Python environment for one project. It helps keep project dependencies separate from other projects.

Create:

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Activate on Windows Command Prompt:

```bat
.venv\Scripts\activate.bat
```

Activate on macOS/Linux:

```bash
source .venv/bin/activate
```

Install a package:

```bash
python -m pip install package_name
```

List installed packages:

```bash
python -m pip list
```

Export dependencies:

```bash
python -m pip freeze > requirements.txt
```

Install dependencies from a file:

```bash
python -m pip install -r requirements.txt
```

Exit the environment:

```bash
deactivate
```

This module's project uses only the Python standard library, so no external package installation is needed.

## 6. Exception handling

An exception is an error event that occurs while a program is running. Exception handling lets a program respond to expected errors instead of stopping unexpectedly.

### `try` and `except`

Place code that may fail inside `try`. Handle a known error in `except`.

```python
try:
    number = int(input("Enter a number: "))
except ValueError:
    print("Please enter a whole number.")
```

### Multiple exceptions

Handle specific exceptions separately when the recovery message differs.

```python
try:
    result = 10 / int(input("Enter divisor: "))
except ValueError:
    print("Enter an integer.")
except ZeroDivisionError:
    print("Divisor cannot be zero.")
```

### `else`

The `else` block runs only if the `try` block raises no exception.

### `finally`

The `finally` block runs whether an exception occurred or not. It is often used for cleanup.

### `raise`

Use `raise` to signal that a value or operation violates a rule.

```python
def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")
```

Prefer catching specific exceptions rather than catching every possible exception.

## 7. Debugging

Debugging is the process of finding and correcting defects in a program.

Useful techniques:

1. Read the complete traceback; the last line usually identifies the exception type and message.
2. Check the line number shown in the traceback.
3. Print variable values and types to inspect program state.
4. Use breakpoints in VS Code to pause execution.
5. Use Step Over, Step Into, and Step Out to follow execution.
6. Test normal input, boundary values, and invalid input.
7. Re-run tests after fixing a problem.

Python's built-in `breakpoint()` pauses execution in the debugger.

## 8. CRUD operations in the final project

CRUD means:

- Create: add a new student record.
- Read: display or search records.
- Update: change an existing student's information.
- Delete: remove a record.

The Student Record Management System stores its main data in JSON and can export the records to CSV.

## 9. Learning outcomes

After completing this module, a learner should be able to:

1. Define and call functions with different argument styles.
2. Return values from functions and use lambda expressions.
3. Create lists with comprehensions.
4. Read, write, and append text files.
5. Store and retrieve data using CSV and JSON.
6. Create and activate a virtual environment.
7. Handle common runtime exceptions.
8. Use basic debugging techniques.
9. Build and test a small CRUD application using file storage.
