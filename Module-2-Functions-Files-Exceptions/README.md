# Codomax Digital – Module 2: Functions, Files & Exception Handling

**Internship module:** Day 6–Day 10  
**Final project:** Student Record Management System  
**Language:** Python 3 (standard library only)

## Learning objectives covered

1. Functions, parameters, return values, lambda functions, and list comprehensions.
2. File handling, CSV/JSON formats, and virtual environments.
3. Exception handling (`try`, `except`, `else`, `finally`) and debugging.
4. A Student Record Management System with Create, Read, Update, Delete (CRUD), JSON persistence, and CSV export.

## Repository contents

```text
Module-2-Functions-Files-Exceptions/
├── README.md
├── LEARNING_NOTES.md
├── Day-6-Functions/
│   └── functions_practice.py
├── Day-7-File-Handling/
│   └── file_handling_practice.py
├── Day-8-CSV-JSON-Virtual-Environment/
│   └── csv_json_practice.py
├── Day-9-Exception-Handling-Debugging/
│   └── exception_handling_practice.py
└── Day-10-Student-Record-Management/
    ├── main.py
    ├── student_manager.py
    ├── students.json
    ├── requirements.txt
    └── .gitignore
```

## Requirements

- Python 3.10 or newer recommended.
- No third-party packages are required. The project uses Python's standard library.

## Run the daily practice files

Open a terminal in this folder and run, for example:

```bash
python Day-6-Functions/functions_practice.py
python Day-7-File-Handling/file_handling_practice.py
python Day-8-CSV-JSON-Virtual-Environment/csv_json_practice.py
python Day-9-Exception-Handling-Debugging/exception_handling_practice.py
```

The file-handling and CSV/JSON examples create their sample files in the current working directory. Run them from a location where you have permission to create files.

## Run the final project

In VS Code, open `Day-10-Student-Record-Management` as the project folder, then run:

```bash
python main.py
```

The application stores records in `students.json` beside the Python files. Choose menu option 6 to export records to `students.csv`.

## Virtual environment setup

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
```

If PowerShell blocks activation, use Command Prompt:

```bat
.venv\Scripts\activate.bat
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
```

Deactivate when finished:

```bash
deactivate
```

## Suggested testing before submission

- Run each daily practice file and inspect the output.
- In the final project, add a student, list students, search by roll number, update a record, delete a record, and export to CSV.
- Try invalid menu choices, a non-integer age, an empty name, and a duplicate roll number.
- Restart the app and confirm that JSON records remain saved.

## GitHub submission

Upload the complete `Module-2-Functions-Files-Exceptions` folder into your existing `Codomax-Python-Internship` repository. Keep the folder name consistent and commit the files.

## Important

The included code is a complete learning starter and final project implementation. Run it yourself, understand each operation, and make sure the files in your GitHub repository are the ones you tested.
