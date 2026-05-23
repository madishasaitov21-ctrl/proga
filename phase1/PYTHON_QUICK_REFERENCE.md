# Python Phase 1 - Quick Reference & Cheatsheet

Quick lookup for the most important Python concepts.

---

## Variables & Types

```python
# Variables (no type declaration needed)
name = "Alice"
age = 25
height = 5.7
is_active = True

# Check type
type(age)  # <class 'int'>

# Type conversion
int("42")      # 42
float("3.14")  # 3.14
str(100)       # "100"
bool(1)        # True
```

---

## Strings

```python
# Creating strings
s = "Hello"
s = 'World'
s = """Multiline
string"""

# String methods
s.upper()           # "HELLO"
s.lower()           # "hello"
s.replace("l", "x") # "hexxo"
s.split(",")        # Split by comma
s.strip()           # Remove whitespace
s.startswith("He")  # True/False

# String formatting
name = "Alice"
age = 25
f"Name: {name}, Age: {age}"  # f-string (preferred)
"Name: {}, Age: {}".format(name, age)
```

---

## Numbers

```python
# Integers and floats
x = 42      # int
y = 3.14    # float

# Arithmetic
10 + 5      # 15
10 - 5      # 5
10 * 5      # 50
10 / 5      # 2.0
10 // 3     # 3 (floor division)
10 % 3      # 1 (remainder)
2 ** 3      # 8 (exponentiation)

# Math functions
abs(-5)           # 5
round(3.14159, 2) # 3.14
max([1, 2, 3])    # 3
min([1, 2, 3])    # 1
sum([1, 2, 3])    # 6
```

---

## Comparisons

```python
10 == 10    # True (equal)
10 != 5     # True (not equal)
10 > 5      # True
10 < 5      # False
10 >= 10    # True
10 <= 5     # False

# Boolean operators
True and False   # False
True or False    # True
not True         # False
```

---

## If Statements

```python
# Basic if
if age >= 18:
    print("Adult")

# If-else
if age >= 18:
    print("Adult")
else:
    print("Minor")

# If-elif-else
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "C"

# One-liner
status = "Adult" if age >= 18 else "Minor"
```

---

## Functions

```python
# Define function
def greet(name):
    return f"Hello, {name}!"

# Call function
greet("Alice")

# Default parameters
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

greet("Alice")  # Uses default
greet("Bob", "Hi")

# Multiple return values
def get_info():
    return "Alice", 25, "NYC"

name, age, city = get_info()

# *args (variable arguments)
def sum_all(*numbers):
    return sum(numbers)

sum_all(1, 2, 3, 4)

# **kwargs (keyword arguments)
def print_info(**info):
    for key, value in info.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=25)
```

---

## Lists

```python
# Create list
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]

# Access elements
fruits[0]    # "apple"
fruits[-1]   # "cherry" (last)
fruits[1:3]  # ["banana", "cherry"]

# Modify
fruits[0] = "orange"
fruits.append("date")
fruits.insert(1, "kiwi")
fruits.remove("apple")
fruits.pop()  # Remove last

# Methods
len(fruits)
"apple" in fruits
fruits.sort()
fruits.reverse()

# List comprehension
squares = [x**2 for x in range(1, 6)]  # [1, 4, 9, 16, 25]
evens = [x for x in range(10) if x % 2 == 0]
```

---

## Dictionaries

```python
# Create dictionary
person = {
    "name": "Alice",
    "age": 25,
    "city": "NYC"
}

# Access values
person["name"]           # "Alice"
person.get("age")        # 25
person.get("country", "USA")  # Default

# Modify
person["age"] = 26       # Update
person["email"] = "a@example.com"  # Add
del person["city"]       # Delete

# Methods
person.keys()     # Keys
person.values()   # Values
person.items()    # Key-value pairs

# Loop through
for key, value in person.items():
    print(f"{key}: {value}")
```

---

## Tuples

```python
# Create tuple
colors = ("red", "green", "blue")
point = (10, 20)

# Access (like lists)
colors[0]      # "red"
colors[1:]     # ("green", "blue")

# Immutable - cannot change
# colors[0] = "yellow"  # Error!

# Unpacking
r, g, b = colors

# Single item needs comma
single = (42,)
```

---

## Sets

```python
# Create set
colors = {"red", "green", "blue"}
unique = {1, 2, 3, 2, 1}  # {1, 2, 3}

# Add/remove
colors.add("yellow")
colors.remove("red")

# Set operations
set1 = {1, 2, 3}
set2 = {2, 3, 4}
set1 & set2  # Intersection: {2, 3}
set1 | set2  # Union: {1, 2, 3, 4}
set1 - set2  # Difference: {1}

# Check membership
1 in set1  # True
```

---

## Loops

```python
# For loop
for fruit in ["apple", "banana", "cherry"]:
    print(fruit)

# For loop with range
for i in range(5):      # 0 to 4
    print(i)

for i in range(1, 10, 2):  # 1 to 9, step 2
    print(i)

# Loop with index
for i, fruit in enumerate(fruits):
    print(f"{i}: {fruit}")

# While loop
count = 0
while count < 5:
    print(count)
    count += 1

# Break and continue
for i in range(10):
    if i == 5:
        break  # Exit loop
    if i == 2:
        continue  # Skip iteration
    print(i)
```

---

## Classes

```python
# Define class
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def bark(self):
        return f"{self.name} says woof!"

# Create object
dog = Dog("Rex", 3)

# Access attributes
dog.name   # "Rex"
dog.age    # 3

# Call methods
dog.bark()  # "Rex says woof!"
```

---

## File Handling

```python
# Write to file
with open("file.txt", "w") as f:
    f.write("Hello, World!")

# Read entire file
with open("file.txt", "r") as f:
    content = f.read()

# Read line by line
with open("file.txt", "r") as f:
    for line in f:
        print(line.strip())

# Append to file
with open("file.txt", "a") as f:
    f.write("\nNew line")

# File modes
# "r" - Read (default)
# "w" - Write (overwrites)
# "a" - Append
# "x" - Create (fails if exists)
```

---

## Error Handling

```python
# Try-except
try:
    number = int("abc")
except ValueError:
    print("Invalid number!")

# Multiple exceptions
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")
except TypeError:
    print("Type error!")

# Try-except-else
try:
    number = int("42")
except ValueError:
    print("Invalid!")
else:
    print(f"Number: {number}")

# Try-except-finally
try:
    f = open("file.txt", "r")
except FileNotFoundError:
    print("File not found!")
finally:
    f.close()

# Raise exception
if age < 0:
    raise ValueError("Age cannot be negative!")
```

---

## Built-in Functions

```python
len(x)              # Length
max([1, 2, 3])      # Maximum
min([1, 2, 3])      # Minimum
sum([1, 2, 3])      # Sum
abs(-5)             # Absolute value
round(3.14, 1)      # Round
sorted([3, 1, 2])   # Sort
reversed([1, 2, 3]) # Reverse
enumerate(list)     # Index and item
zip([1, 2], [3, 4]) # Combine lists
map(func, list)     # Apply function
filter(func, list)  # Filter items
```

---

## Useful Methods

```python
# String
s.upper(), s.lower(), s.strip(), s.split(), s.replace()

# List
list.append(), list.extend(), list.insert(), list.remove(), list.pop()
list.sort(), list.reverse(), list.count(), list.index()

# Dictionary
dict.keys(), dict.values(), dict.items(), dict.get(), dict.pop()

# Set
set.add(), set.remove(), set.clear(), set.union(), set.intersection()
```

---

## Operators Summary

```python
# Arithmetic
+, -, *, /, //, %, **

# Comparison
==, !=, <, >, <=, >=

# Logical
and, or, not

# Assignment
=, +=, -=, *=, /=

# Membership
in, not in

# Identity
is, is not
```

---

## Print & Input

```python
# Print
print("Hello")
print(x, y, z)              # Multiple
print(x, end="")            # No newline
print(x, y, sep=", ")       # Custom separator

# Input (always returns string)
name = input("Enter name: ")
age = int(input("Enter age: "))
```

---

## Common Patterns

```python
# List comprehension
[x**2 for x in range(10)]
[x for x in range(10) if x % 2 == 0]

# Dictionary comprehension
{x: x**2 for x in range(5)}

# Check if exists
if "apple" in fruits:
    print("Found!")

# Get with default
value = dictionary.get("key", "default")

# Count occurrences
count = list.count(item)

# Find index
index = list.index(item)
```

---

## Tips & Tricks

- Use f-strings for formatting: `f"{name}: {age}"`
- Use `with` for file handling (auto-closes)
- Use list comprehensions instead of loops when possible
- Use `enumerate()` when you need index
- Use `zip()` to pair items from lists
- Functions should have single responsibility
- Use meaningful variable names
- Comment complex logic
- Test your code with different inputs

---

**Keep this handy while practicing! 🚀**
