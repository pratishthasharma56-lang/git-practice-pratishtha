# 1. Print name, branch, year, and introduction
print("Hello, World!")
print("Name: Pratishtha Sharma")
print("Branch: Electronics and Communication Engineering")
print("Year: 1st Year")
print("Intro: I am learning Python to build practical projects and strengthen my coding skills.\n")

student_name = "Pratishtha Sharma"
roll_number = "ECE101"
age = 19
cgpa = 8.7

print("--- Student Details ---")
print(f"Name: {student_name}")
print(f"Roll Number: {roll_number}")
print(f"Age: {age}")
print(f"CGPA: {cgpa}\n")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print(f"Sum: {num1 + num2}")
print(f"Difference: {num1 - num2}")
print(f"Product: {num1 * num2}")
if num2 != 0:
    print(f"Quotient: {num1 / num2}")
else:
    print("Quotient: Cannot divide by zero")