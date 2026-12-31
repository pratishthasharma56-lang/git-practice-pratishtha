FILE_NAME = "sample_student.txt"

with open("notes.txt", "w") as f:
    f.write("Hello! This is a test file for Python file handling.\n")

with open("notes.txt", "r") as f:
    print("Content of notes.txt:", f.read())


name = input("Enter student name: ")
try:
    marks = float(input("Enter student marks: "))
    with open(FILE_NAME, "a") as f:
        f.write(f"{name},{marks}\n")
    print("Saved successfully!\n")
except ValueError:
    print("Invalid input! Marks must be a number.\n")


try:
    with open(FILE_NAME, "r") as f:
        content = f.read().strip()
        if not content:
            print("The data file is currently empty.")
        else:
            print("--- Saved Student Records ---")
            for line in content.splitlines():
                s_name, s_marks = line.split(",")
                print(f"Name: {s_name} | Marks: {s_marks}")
except FileNotFoundError:
    print(f"Error: '{FILE_NAME}' does not exist yet.")