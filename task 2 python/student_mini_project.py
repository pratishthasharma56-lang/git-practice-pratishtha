import os

FILE_NAME = "students.txt"

def load_students():
    """Loads student records from the file safely."""
    students = []
    if not os.path.exists(FILE_NAME):
        return students

    try:
        with open(FILE_NAME, "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|")
                if len(parts) == 3:
                    roll, name, marks_str = parts
                    marks = [float(m) for m in marks_str.split(",") if m]
                    students.append({
                        "roll": roll,
                        "name": name,
                        "marks": marks
                    })
    except (ValueError, OSError) as e:
        print(f"Warning: Could not read file properly ({e}).")
    return students

def save_students(students):
    """Saves all student records to the file."""
    with open(FILE_NAME, "w") as f:
        for s in students:
            marks_str = ",".join(str(m) for m in s["marks"])
            f.write(f"{s['roll']}|{s['name']}|{marks_str}\n")

def add_student(students):
    roll = input("Enter Roll Number: ").strip()
    if any(s["roll"] == roll for s in students):
        print("A student with this roll number already exists.")
        return

    name = input("Enter Student Name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    marks_input = input("Enter marks separated by spaces (e.g., 85 90 78): ").strip()
    try:
        marks = [float(m) for m in marks_input.split()]
        if not marks:
            raise ValueError("No marks entered.")
        if any(m < 0 or m > 100 for m in marks):
            print("Warning: Marks are usually between 0 and 100.")
    except ValueError:
        print("Invalid input! Please enter numeric marks separated by spaces.")
        return

    students.append({"roll": roll, "name": name, "marks": marks})
    save_students(students)
    print(f"Student '{name}' added successfully!")

def view_students(students):
    if not students:
        print("No student records found.")
        return

    print("\n" + "-" * 55)
    print(f"{'Roll No':<12} {'Name':<20} {'Marks'}")
    print("-" * 55)
    for s in students:
        marks_display = ", ".join(str(m) for m in s["marks"])
        print(f"{s['roll']:<12} {s['name']:<20} {marks_display}")
    print("-" * 55)

def search_student(students):
    roll = input("Enter Roll Number to search: ").strip()
    for s in students:
        if s["roll"] == roll:
            avg = sum(s["marks"]) / len(s["marks"]) if s["marks"] else 0
            print("\n--- Student Found ---")
            print(f"Roll Number : {s['roll']}")
            print(f"Name        : {s['name']}")
            print(f"Marks       : {s['marks']}")
            print(f"Average     : {avg:.2f}")
            return
    print("Student not found.")

def calculate_average(students):
    if not students:
        print("No student records available.")
        return

    roll = input("Enter Roll Number (or press Enter for all students): ").strip()
    if roll:
        for s in students:
            if s["roll"] == roll:
                avg = sum(s["marks"]) / len(s["marks"]) if s["marks"] else 0
                print(f"Average marks for {s['name']} ({s['roll']}): {avg:.2f}")
                return
        print("Student not found.")
    else:
        print("\n--- Average Marks ---")
        for s in students:
            avg = sum(s["marks"]) / len(s["marks"]) if s["marks"] else 0
            print(f"{s['roll']} - {s['name']}: {avg:.2f}")

def main():
    students = load_students()
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student by roll number")
        print("4. Calculate average marks")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            calculate_average(students)
        elif choice == "5":
            print("Exiting Student Management System. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number from 1 to 5.")

if __name__ == "__main__":
    main()