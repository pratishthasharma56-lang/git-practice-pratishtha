# 1. Print numbers from 1 to 100
print("Numbers 1 to 100:")
for i in range(1, 101):
    print(i, end=" ")
print("\n")

# 2. Multiplication table
num = int(input("Enter a number for its multiplication table: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
print()

# 3. Sum of all numbers from 1 to N
n = int(input("Enter N to find sum from 1 to N: "))
total = 0
for i in range(1, n + 1):
    total += i
print(f"Sum from 1 to {n} is {total}\n")

# 4. Count vowels in a word
word = input("Enter a word: ")
vowels = "aeiouAEIOU"
vowel_count = sum(1 for ch in word if ch in vowels)
print(f"Vowel count in '{word}': {vowel_count}\n")

# 5. Print all prime numbers between 1 and 100
print("Prime numbers between 1 and 100:")
for num in range(2, 101):
    is_prime = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print(num, end=" ")
print()