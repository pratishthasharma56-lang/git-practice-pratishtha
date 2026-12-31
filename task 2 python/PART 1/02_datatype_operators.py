
count = 10            # int
price = 99.95         # float
language = "Python"   # str
is_fun = True         # bool

print(f"int: {count} ({type(count)})")
print(f"float: {price} ({type(price)})")
print(f"str: {language} ({type(language)})")
print(f"bool: {is_fun} ({type(is_fun)})\n")

# 2. Celsius to Fahrenheit
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius}°C = {fahrenheit:.2f}°F\n")

# 3. Area and perimeter of a rectangle
length = float(input("Enter rectangle length: "))
width = float(input("Enter rectangle width: "))
area = length * width
perimeter = 2 * (length + width)
print(f"Area: {area}, Perimeter: {perimeter}\n")

# 4. Comparison and logical operators
a, b = 15, 20
print("--- Operators ---")
print(f"a == b: {a == b}")
print(f"a < b: {a < b}")
print(f"a != b: {a != b}")
print(f"(a < b) and (a > 10): {(a < b) and (a > 10)}")
print(f"(a > b) or (b == 20): {(a > b) or (b == 20)}")
print(f"not (a == b): {not (a == b)}")