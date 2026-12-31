# 1. Largest of three numbers
def largest_of_three(a, b, c):
    return max(a, b, c)

# 2. Check whether a number is prime
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

# 3. Average
def calculate_average(marks_list):
    if not marks_list:
        return 0
    return sum(marks_list) / len(marks_list)

# 4. Calculator using separate functions
def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b

print("Largest of (12, 45, 30):", largest_of_three(12, 45, 30))
print("Is 17 prime?", is_prime(17))
print("Average of [85, 90, 78, 92]:", calculate_average([85, 90, 78, 92]))

print("\n--- Function Calculator ---")
print("10 + 5 =", add(10, 5))
print("10 - 5 =", subtract(10, 5))
print("10 * 5 =", multiply(10, 5))
print("10 / 5 =", divide(10, 5))