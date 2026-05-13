#!/usr/bin/env python3
"""
Phase 1.1: Hello World & Python Basics
Topics: Variables, data types, print, input, operators

Coming from C++? Notice:
- No type declarations
- No semicolons
- Simpler syntax overall
"""

# ============================================================================
# 1. HELLO WORLD
# ============================================================================

print("Hello, World!")
print("Welcome to Python!")


# ============================================================================
# 2. VARIABLES & DATA TYPES
# ============================================================================

# Variables are declared just by assigning
name = "Alice"
age = 25
height = 5.7
is_student = True

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Height: {height}")
print(f"Is student: {is_student}")

# Check the type of a variable
print(f"Type of name: {type(name)}")
print(f"Type of age: {type(age)}")
print(f"Type of height: {type(height)}")
print(f"Type of is_student: {type(is_student)}")


# ============================================================================
# 3. TYPE CONVERSION
# ============================================================================

# Convert between types
string_number = "42"
number = int(string_number)  # Convert string to int
print(f"String '42' as int: {number}")

# Float to int (truncates decimal)
float_value = 3.99
int_value = int(float_value)
print(f"3.99 as int: {int_value}")  # Output: 3

# Int to string
count = 10
text = str(count)
print(f"Int 10 as string: {text}")
print(f"Type: {type(text)}")


# ============================================================================
# 4. BASIC ARITHMETIC
# ============================================================================

a = 10
b = 3

print(f"{a} + {b} = {a + b}")  # Addition: 13
print(f"{a} - {b} = {a - b}")  # Subtraction: 7
print(f"{a} * {b} = {a * b}")  # Multiplication: 30
print(f"{a} / {b} = {a / b}")  # Division: 3.333...
print(f"{a} // {b} = {a // b}")  # Floor division: 3
print(f"{a} % {b} = {a % b}")  # Modulo (remainder): 1
print(f"{a} ** {b} = {a ** b}")  # Exponentiation: 1000


# ============================================================================
# 5. STRING OPERATIONS
# ============================================================================

first_name = "John"
last_name = "Doe"

# String concatenation
full_name = first_name + " " + last_name
print(f"Full name: {full_name}")

# String methods
print(f"Uppercase: {full_name.upper()}")
print(f"Lowercase: {full_name.lower()}")
print(f"Length: {len(full_name)}")

# String repetition
print("Ha" * 3)  # Output: HaHaHa

# String slicing
text = "Python"
print(f"First 3 chars: {text[0:3]}")  # Output: Pyt
print(f"Last 2 chars: {text[-2:]}")   # Output: on


# ============================================================================
# 6. USER INPUT
# ============================================================================

# Get input from user (always returns a string)
print("\n--- Let's get some input ---")
user_name = input("What's your name? ")
print(f"Nice to meet you, {user_name}!")

# Convert input to the type you need
user_age = int(input("How old are you? "))
print(f"You are {user_age} years old.")


# ============================================================================
# 7. EXERCISE TIME!
# ============================================================================

print("\n--- EXERCISE 1 ---")
# TODO: Create variables for a person:
#   - favorite_color (string)
#   - lucky_number (int)
#   - gpa (float)
# Then print them in a nice format

# Your code here:


print("\n--- EXERCISE 2 ---")
# TODO: Ask user for their name and age
#   Then calculate how old they'll be in 10 years
#   Print the result

# Your code here:


print("\n--- EXERCISE 3 ---")
# TODO: Ask user for 2 numbers
#   Calculate: sum, difference, product, quotient
#   Print all results

# Your code here:
