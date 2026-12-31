# 1. List of five subject names
subjects = ["Mathematics", "Physics", "Computer Science", "English", "Electronics"]
print("Subjects:")
for subj in subjects:
    print("-", subj)
print()


marks = []
for i in range(5):
    m = float(input(f"Enter marks for subject {i + 1}: "))
    marks.append(m)

print(f"Total: {sum(marks)}")
print(f"Average: {sum(marks) / len(marks):.2f}")
print(f"Highest: {max(marks)}")
print(f"Lowest: {min(marks)}\n")

#Dictionary 
student = {
    "name": "Alex Sharma",
    "roll_number": "CS101",
    "marks": marks
}
print("Student Dictionary:", student, "\n")

names = ["Aarav", "Priya", "Rohan", "Sneha", "Vikram"]
search_name = input("Enter a name to search: ")
if search_name in names:
    print(f"'{search_name}' exists in the list.\n")
else:
    print(f"'{search_name}' was NOT found in the list.\n")

# 5. Count frequency
text = input("Enter a string to count characters: ")
freq = {}
for ch in text:
    freq[ch] = freq.get(ch, 0) + 1
print("Character frequencies:", freq)