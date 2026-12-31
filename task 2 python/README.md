# Python Beginner Challenge (Task 2)

This repository contains my solutions for the **Python Beginner Challenge**, including core Python fundamental exercises and a menu-driven **Student Management System** mini-project.

## Repository Structure
- `PART 1/`: Practice scripts covering:
  1. `01_getting_started.py` – Output, variables, and basic arithmetic input
  2. `02_datatypes_operators.py` – Data types, temperature conversion, geometry, and operators
  3. `03_conditionals.py` – `if-elif-else`, leap year, and simple calculator
  4. `04_loops.py` – `for` loops, multiplication tables, vowel counter, and prime numbers
  5. `05_strings_lists_dicts.py` – Lists, dictionaries, searching, and character frequency
  6. `06_functions.py` – Reusable functions and function-based calculator
  7. `07_file_error_handling.py` – File read/write and `try-except` error handling
- `student_mini_project.py` – Command-line Student Management System with persistent file storage (`students.txt`).

## How to Run
Make sure Python 3 is installed on your machine. Open a terminal in the `task 2 python` folder and run:
python student_mini_project.py

## Python Concepts Used
- **Data Structures:** Lists and dictionaries to store and organize student records.
- **Functions:** Modularized code for loading, saving, adding, viewing, searching, and calculating averages.
- **Control Flow:** `while` loop for the interactive menu and `if-elif-else` for menu routing and validation.
- **File Handling:** Reading and writing records to a `.txt` file using context managers (`with open(...)`).
- **Error Handling:** `try-except` blocks to safely handle invalid numeric inputs and missing/corrupted files.