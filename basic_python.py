# ============================================
# BASIC PYTHON LEARNING FILE
# ============================================

# 1. PRINTING AND BASIC OUTPUT
print("Hello World!")
print("Welcome to Python learning")

# 2. VARIABLES AND DATA TYPES
# Variables store data
name = "Avadh"
age = 25
height = 5.8
is_student = True

print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is student:", is_student)

# 3. BASIC FUNCTIONS (like your example)
def hello(a):
    print("Hello,", a)

def greet_person(name, age):
    print(f"Hi {name}! You are {age} years old.")

# Call the functions
hello("Avadh")
greet_person("Avadh", 25)

# 4. BASIC MATH OPERATIONS
x = 10
y = 3

print("\n--- Math Operations ---")
print("Addition:", x + y)
print("Subtraction:", x - y)
print("Multiplication:", x * y)
print("Division:", x / y)
print("Integer Division:", x // y)
print("Remainder:", x % y)
print("Power:", x ** y)

# 5. STRINGS
print("\n--- String Operations ---")
first_name = "Avadh"
last_name = "Raiyani"
full_name = first_name + " " + last_name
print("Full name:", full_name)
print("Length of name:", len(full_name))
print("Uppercase:", full_name.upper())
print("Lowercase:", full_name.lower())

# 6. LISTS (Collections of items)
print("\n--- Lists ---")
fruits = ["apple", "banana", "orange", "mango"]
numbers = [1, 2, 3, 4, 5]

print("Fruits:", fruits)
print("First fruit:", fruits[0])
print("Last fruit:", fruits[-1])

# Add to list
fruits.append("grape")
print("After adding grape:", fruits)

# 7. LOOPS
print("\n--- Loops ---")
# For loop with list
print("All fruits:")
for fruit in fruits:
    print("-", fruit)

# For loop with numbers
print("Numbers 1 to 5:")
for i in range(1, 6):
    print("Number:", i)

# While loop
print("Countdown:")
count = 5
while count > 0:
    print(count)
    count = count - 1
print("Done!")

# 8. CONDITIONALS (if/else)
print("\n--- Conditionals ---")
age = 18

if age >= 18:
    print("You are an adult")
else:
    print("You are a minor")

# Multiple conditions
score = 85
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: F")

# 9. DICTIONARIES (Key-Value pairs)
print("\n--- Dictionaries ---")
person = {
    "name": "Avadh",
    "age": 25,
    "city": "Mumbai",
    "is_student": True
}

print("Person info:", person)
print("Name:", person["name"])
print("Age:", person["age"])

# 10. FUNCTIONS WITH RETURN VALUES
def add_numbers(a, b):
    result = a + b
    return result

def calculate_area(length, width):
    area = length * width
    return area

print("\n--- Functions with Return ---")
sum_result = add_numbers(10, 5)
print("10 + 5 =", sum_result)

room_area = calculate_area(12, 10)
print("Room area:", room_area, "square feet")

# 11. INPUT FROM USER (uncomment to try)
# print("\n--- User Input ---")
# user_name = input("What's your name? ")
# print("Nice to meet you,", user_name)

print("\n--- End of Basic Python Examples ---")