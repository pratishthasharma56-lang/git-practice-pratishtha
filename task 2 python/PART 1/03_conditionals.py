# 1. Even or Odd
num = int(input("Enter an integer to check even/odd: "))
if num % 2 == 0:
    print(f"{num} is Even.\n")
else:
    print(f"{num} is Odd.\n")

# 2. Grade calculator
marks = float(input("Enter marks (0-100): "))
if marks >= 90:
    grade = "A+"
elif marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 60:
    grade = "C"
elif marks >= 50:
    grade = "D"
else:
    grade = "F"
print(f"Grade: {grade}\n")

# 3. Leap year check
year = int(input("Enter a year: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a Leap Year.\n")
else:
    print(f"{year} is NOT a Leap Year.\n")

# 4. Simple calculator
n1 = float(input("Enter first number: "))
op = input("Enter operator (+, -, *, /): ")
n2 = float(input("Enter second number: "))

if op == "+":
    print(f"Result: {n1 + n2}")
elif op == "-":
    print(f"Result: {n1 - n2}")
elif op == "*":
    print(f"Result: {n1 * n2}")
elif op == "/":
    if n2 != 0:
        print(f"Result: {n1 / n2}")
    else:
        print("Error: Division by zero!")
else:
    print("Invalid operator.")