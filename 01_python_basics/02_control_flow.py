#!/usr/bin/env python3
"""
Phase 1.2: Control Flow
Topics: if/elif/else, for loops, while loops, list comprehensions

In Python, indentation (not braces) defines code blocks!
"""

# ============================================================================
# 1. IF / ELIF / ELSE
# ============================================================================

print("=" * 50)
print("SECTION 1: IF / ELIF / ELSE")
print("=" * 50)

age = 20

if age < 13:
    print("You are a child.")
elif age < 18:
    print("You are a teenager.")
elif age < 65:
    print("You are an adult.")
else:
    print("You are a senior.")


# ============================================================================
# 2. LOGICAL OPERATORS
# ============================================================================

print("\n" + "=" * 50)
print("SECTION 2: LOGICAL OPERATORS (and, or, not)")
print("=" * 50)

temperature = 25
humidity = 60

# AND: Both conditions must be true
if temperature > 20 and humidity < 70:
    print("Perfect weather!")

# OR: At least one condition must be true
if temperature < 0 or temperature > 30:
    print("Extreme temperature!")

# NOT: Inverts the condition
is_raining = False
if not is_raining:
    print("No rain, let's go outside!")


# ============================================================================
# 3. FOR LOOPS
# ============================================================================

print("\n" + "=" * 50)
print("SECTION 3: FOR LOOPS")
print("=" * 50)

# Loop through numbers
print("\n--- Loop from 0 to 4 ---")
for i in range(5):  # range(5) = 0, 1, 2, 3, 4
    print(f"i = {i}")

# Loop through a list
print("\n--- Loop through a list ---")
fruits = ["apple", "banana", "orange", "grape"]
for fruit in fruits:
    print(f"I like {fruit}")

# Loop with range (start, stop, step)
print("\n--- Loop with custom range ---")
for i in range(1, 10, 2):  # Start at 1, stop before 10, step by 2
    print(i)  # Output: 1, 3, 5, 7, 9

# Loop with enumerate (get index and value)
print("\n--- Loop with enumerate ---")
colors = ["red", "green", "blue"]
for index, color in enumerate(colors):
    print(f"{index}: {color}")


# ============================================================================
# 4. WHILE LOOPS
# ============================================================================

print("\n" + "=" * 50)
print("SECTION 4: WHILE LOOPS")
print("=" * 50)

# Count down
print("\n--- Countdown ---")
counter = 5
while counter > 0:
    print(counter)
    counter -= 1  # Same as: counter = counter - 1
print("Blastoff!")

# Get valid input
print("\n--- Get valid input (while loop) ---")
# Uncomment to test with real input:
# while True:
#     user_input = input("Enter a number between 1-10: ")
#     number = int(user_input)
#     if 1 <= number <= 10:
#         print(f"Great! You entered {number}")
#         break
#     else:
#         print("That's not in the range. Try again.")


# ============================================================================
# 5. BREAK & CONTINUE
# ============================================================================

print("\n" + "=" * 50)
print("SECTION 5: BREAK & CONTINUE")
print("=" * 50)

# BREAK: Exit the loop immediately
print("\n--- Using break ---")
for i in range(10):
    if i == 5:
        print("Found 5! Exiting loop.")
        break
    print(i)

# CONTINUE: Skip to next iteration
print("\n--- Using continue ---")
for i in range(5):
    if i == 2:
        print("Skipping 2")
        continue
    print(f"Number: {i}")


# ============================================================================
# 6. LIST COMPREHENSIONS (PYTHONIC!)
# ============================================================================

print("\n" + "=" * 50)
print("SECTION 6: LIST COMPREHENSIONS")
print("=" * 50)

# Traditional way
print("\n--- Traditional: Create list of squares ---")
squares_traditional = []
for i in range(1, 6):
    squares_traditional.append(i ** 2)
print(squares_traditional)  # Output: [1, 4, 9, 16, 25]

# Pythonic way (list comprehension)
print("\n--- Pythonic: List comprehension ---")
squares = [i ** 2 for i in range(1, 6)]
print(squares)  # Same output: [1, 4, 9, 16, 25]

# List comprehension with condition
print("\n--- List comprehension with if ---")
even_numbers = [i for i in range(1, 11) if i % 2 == 0]
print(even_numbers)  # Output: [2, 4, 6, 8, 10]

# More examples
print("\n--- Uppercase all words ---")
words = ["hello", "world", "python"]
uppercase_words = [word.upper() for word in words]
print(uppercase_words)  # Output: ['HELLO', 'WORLD', 'PYTHON']


# ============================================================================
# 7. NESTED LOOPS
# ============================================================================

print("\n" + "=" * 50)
print("SECTION 7: NESTED LOOPS")
print("=" * 50)

print("\n--- Multiplication table ---")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} * {j} = {i * j}", end="  ")
    print()  # Newline


# ============================================================================
# 8. EXERCISE TIME!
# ============================================================================

print("\n" + "=" * 50)
print("EXERCISE TIME!")
print("=" * 50)

print("\n--- EXERCISE 1: Grade converter ---")
# TODO: Ask user for a score (0-100)
#   If score >= 90: A
#   If score >= 80: B
#   If score >= 70: C
#   If score >= 60: D
#   Otherwise: F
# Your code here:


print("\n--- EXERCISE 2: Sum of numbers ---")
# TODO: Use a for loop to calculate the sum of numbers 1 to 100
#   Hint: Use range(1, 101) and a variable to accumulate
# Your code here:


print("\n--- EXERCISE 3: Create a list of multiples ---")
# TODO: Create a list of all multiples of 3 from 1 to 30
#   Use a list comprehension!
# Your code here:


print("\n--- EXERCISE 4: Find numbers ---")
# TODO: Find all numbers from 1 to 50 that are divisible by both 3 and 5
#   Hint: Use modulo (%) operator and list comprehension
# Your code here:
