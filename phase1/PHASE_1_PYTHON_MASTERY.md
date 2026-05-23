# Phase 1: Python Mastery Guide

Master Python fundamentals. By the end, you'll understand how to think in code.

---

## Table of Contents

1. [Variables & Data Types](#variables--data-types)
2. [Operators](#operators)
3. [Control Flow](#control-flow)
4. [Functions](#functions)
5. [Data Structures](#data-structures)
6. [Loops](#loops)
7. [Classes & OOP](#classes--oop)
8. [File Handling](#file-handling)
9. [Error Handling](#error-handling)
10. [Projects](#projects)

---

## Variables & Data Types

### What Are Variables?

A variable is a container that stores data. Think of it as a labeled box where you put information.

```python
# Creating a variable
name = "Alice"
age = 25
height = 5.7
is_student = True
```

### Basic Data Types

Python has several built-in data types:

#### 1. **String** — text data
```python
# Strings can use single or double quotes
greeting = "Hello"
message = 'Hello World'
multiline = """This is
a multiline
string"""

print(greeting)  # Output: Hello
print(len(greeting))  # Output: 5 (length)
```

**String Operations:**
```python
# Concatenation (combining strings)
first_name = "John"
last_name = "Doe"
full_name = first_name + " " + last_name
print(full_name)  # Output: John Doe

# String formatting (modern way - f-strings)
age = 30
print(f"My name is {first_name} and I am {age} years old")
# Output: My name is John and I am 30 years old

# String methods
text = "hello"
print(text.upper())  # HELLO
print(text.capitalize())  # Hello
print(text.replace("l", "x"))  # hexxo
```

#### 2. **Integer** — whole numbers
```python
count = 42
temperature = -5
population = 1_000_000  # underscore for readability

print(type(count))  # Output: <class 'int'>
```

#### 3. **Float** — decimal numbers
```python
price = 19.99
pi = 3.14159
result = 10 / 3  # Division always returns float

print(type(price))  # Output: <class 'float'>
```

#### 4. **Boolean** — True or False
```python
is_active = True
is_deleted = False

print(type(is_active))  # Output: <class 'bool'>
```

### Type Conversion

Convert between types:

```python
# String to integer
age_string = "25"
age_int = int(age_string)
print(age_int + 5)  # Output: 30

# Integer to string
count = 42
count_string = str(count)
print(count_string + " items")  # Output: 42 items

# String to float
price_string = "19.99"
price_float = float(price_string)
print(price_float * 2)  # Output: 39.98

# To boolean
print(bool(1))  # True
print(bool(0))  # False
print(bool(""))  # False
print(bool("hello"))  # True
```

---

## Operators

### Arithmetic Operators

```python
# Addition
result = 10 + 5  # 15

# Subtraction
result = 10 - 5  # 5

# Multiplication
result = 10 * 5  # 50

# Division (always returns float)
result = 10 / 5  # 2.0

# Floor Division (rounds down)
result = 10 // 3  # 3
result = -10 // 3  # -4

# Modulo (remainder)
result = 10 % 3  # 1
result = 10 % 2  # 0

# Exponentiation (power)
result = 2 ** 3  # 8 (2 to the power of 3)
result = 10 ** 2  # 100
```

### Comparison Operators

Return True or False:

```python
# Equal to
print(10 == 10)  # True
print(10 == 5)  # False

# Not equal to
print(10 != 5)  # True
print(10 != 10)  # False

# Greater than
print(10 > 5)  # True

# Less than
print(10 < 5)  # False

# Greater than or equal
print(10 >= 10)  # True

# Less than or equal
print(5 <= 10)  # True
```

### Logical Operators

Combine conditions:

```python
age = 25

# AND (both must be True)
if age > 18 and age < 65:
    print("Working age")  # This prints

# OR (at least one must be True)
if age < 13 or age > 65:
    print("Not working age")
else:
    print("You could work")  # This prints

# NOT (reverses the boolean)
is_raining = True
if not is_raining:
    print("Go outside")
else:
    print("Stay inside")  # This prints
```

### Assignment Operators

```python
x = 10

# Add and assign
x += 5  # x = x + 5, so x is now 15

# Subtract and assign
x -= 3  # x is now 12

# Multiply and assign
x *= 2  # x is now 24

# Divide and assign
x /= 4  # x is now 6.0

# Multiple assignment
a, b, c = 1, 2, 3
print(a, b, c)  # 1 2 3
```

---

## Control Flow

### If Statements

Make decisions in your code:

```python
age = 20

# Basic if
if age >= 18:
    print("You are an adult")

# if-else
if age >= 18:
    print("You can vote")
else:
    print("You cannot vote yet")

# if-elif-else (multiple conditions)
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

print(f"Your grade is: {grade}")  # Output: Your grade is: B
```

### Ternary Operator (one-line if-else)

```python
age = 25
status = "Adult" if age >= 18 else "Child"
print(status)  # Adult
```

### Nested If Statements

```python
age = 25
has_license = True

if age >= 18:
    if has_license:
        print("You can drive")
    else:
        print("Get your license first")
else:
    print("Too young to drive")
```

---

## Functions

Functions are reusable blocks of code.

### Basic Function

```python
# Define a function
def greet(name):
    """This function greets someone"""
    message = f"Hello, {name}!"
    print(message)

# Call the function
greet("Alice")  # Output: Hello, Alice!
greet("Bob")  # Output: Hello, Bob!
```

### Functions with Return Values

```python
def add(a, b):
    """Add two numbers and return the result"""
    return a + b

result = add(5, 3)
print(result)  # Output: 8

# Functions can return multiple values
def get_min_max(numbers):
    """Return minimum and maximum"""
    return min(numbers), max(numbers)

numbers = [1, 5, 3, 9, 2]
min_val, max_val = get_min_max(numbers)
print(f"Min: {min_val}, Max: {max_val}")  # Min: 1, Max: 9
```

### Default Parameters

```python
def greet(name, greeting="Hello"):
    """Greet with customizable greeting"""
    return f"{greeting}, {name}!"

print(greet("Alice"))  # Output: Hello, Alice!
print(greet("Bob", "Hi"))  # Output: Hi, Bob!
```

### Keyword Arguments

```python
def describe_person(name, age, city="Unknown"):
    return f"{name} is {age} years old and lives in {city}"

# Using keyword arguments
print(describe_person(name="Alice", age=25, city="NYC"))
print(describe_person(age=30, name="Bob"))  # Order doesn't matter
```

### *args and **kwargs

Handle variable number of arguments:

```python
# *args - for variable number of arguments
def sum_all(*numbers):
    """Sum all provided numbers"""
    total = 0
    for num in numbers:
        total += num
    return total

print(sum_all(1, 2, 3))  # 6
print(sum_all(1, 2, 3, 4, 5))  # 15

# **kwargs - for keyword arguments
def print_info(**info):
    """Print key-value pairs"""
    for key, value in info.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=25, city="NYC")
# Output:
# name: Alice
# age: 25
# city: NYC

# Combining both
def flexible_function(a, b, *args, **kwargs):
    print(f"a: {a}, b: {b}")
    print(f"Extra args: {args}")
    print(f"Extra kwargs: {kwargs}")

flexible_function(1, 2, 3, 4, name="Alice", age=25)
# Output:
# a: 1, b: 2
# Extra args: (3, 4)
# Extra kwargs: {'name': 'Alice', 'age': 25}
```

### Lambda Functions (Anonymous Functions)

Short, one-line functions:

```python
# Regular function
def square(x):
    return x ** 2

# Lambda equivalent
square_lambda = lambda x: x ** 2

print(square(5))  # 25
print(square_lambda(5))  # 25

# Lambda with multiple arguments
add = lambda x, y: x + y
print(add(3, 5))  # 8

# Lambda commonly used with map, filter, sorted
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print(doubled)  # [2, 4, 6, 8, 10]
```

---

## Data Structures

### 1. Lists — ordered, mutable

```python
# Creating lists
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]
empty = []

# Accessing elements (0-indexed)
print(fruits[0])  # apple
print(fruits[-1])  # cherry (last item)
print(fruits[1:3])  # ['banana', 'cherry'] (slice)

# Modifying lists
fruits[0] = "orange"  # Change element
fruits.append("date")  # Add to end
fruits.insert(1, "blueberry")  # Insert at position
fruits.extend(["grape", "kiwi"])  # Add multiple
removed = fruits.pop()  # Remove and return last item
fruits.remove("apple")  # Remove by value

# List operations
print(len(fruits))  # Length
print("apple" in fruits)  # Check if item exists
print(fruits.count("apple"))  # Count occurrences
fruits.sort()  # Sort in place
print(sorted(fruits))  # Return sorted copy

# List comprehension (creating lists efficiently)
squares = [x**2 for x in range(1, 6)]
print(squares)  # [1, 4, 9, 16, 25]

even_numbers = [x for x in range(10) if x % 2 == 0]
print(even_numbers)  # [0, 2, 4, 6, 8]
```

### 2. Tuples — ordered, immutable

```python
# Creating tuples
colors = ("red", "green", "blue")
single_item = (42,)  # Note the comma for single item
coordinates = (10, 20)

# Accessing (same as lists)
print(colors[0])  # red
print(colors[1:])  # ('green', 'blue')

# Tuples are immutable (cannot change)
# colors[0] = "yellow"  # This would cause an error

# Unpacking tuples
r, g, b = colors
print(r, g, b)  # red green blue

# Tuple operations
print(len(colors))  # 3
print("red" in colors)  # True
print(colors.count("red"))  # 1

# Why use tuples?
# 1. Faster than lists
# 2. Can be used as dictionary keys
# 3. Safer (immutable)
```

### 3. Dictionaries — key-value pairs

```python
# Creating dictionaries
person = {
    "name": "Alice",
    "age": 25,
    "city": "NYC"
}

# Accessing values
print(person["name"])  # Alice
print(person.get("age"))  # 25
print(person.get("country", "Unknown"))  # Unknown (default)

# Modifying dictionaries
person["age"] = 26  # Update
person["email"] = "alice@example.com"  # Add new
del person["city"]  # Delete

# Dictionary methods
print(person.keys())  # dict_keys(['name', 'age', 'email'])
print(person.values())  # dict_values(['Alice', 26, 'alice@example.com'])
print(person.items())  # key-value pairs

# Checking if key exists
if "name" in person:
    print(person["name"])

# Looping through dictionary
for key, value in person.items():
    print(f"{key}: {value}")

# Dictionary comprehension
squares = {x: x**2 for x in range(1, 6)}
print(squares)  # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
```

### 4. Sets — unordered, unique items

```python
# Creating sets
colors = {"red", "green", "blue"}
unique_numbers = {1, 2, 3, 2, 1}  # Duplicates removed
print(unique_numbers)  # {1, 2, 3}

# Set operations
colors.add("yellow")
colors.remove("red")

# Set algebra
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print(set1 & set2)  # Intersection: {3, 4}
print(set1 | set2)  # Union: {1, 2, 3, 4, 5, 6}
print(set1 - set2)  # Difference: {1, 2}

# Checking membership
print(1 in set1)  # True
```

---

## Loops

### For Loops

Execute code a fixed number of times:

```python
# Loop through a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# Loop through a range
for i in range(5):
    print(i)  # 0 1 2 3 4

# range with start, stop, step
for i in range(1, 10, 2):
    print(i)  # 1 3 5 7 9

# Loop with index
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")
    # 0: apple
    # 1: banana
    # 2: cherry

# Loop through dictionary
person = {"name": "Alice", "age": 25}
for key, value in person.items():
    print(f"{key}: {value}")

# Nested loops
for i in range(3):
    for j in range(3):
        print(f"({i}, {j})", end=" ")
    print()
```

### While Loops

Execute while a condition is true:

```python
# Basic while loop
count = 0
while count < 5:
    print(count)
    count += 1

# While loop with break
while True:
    user_input = input("Enter 'quit' to exit: ")
    if user_input == "quit":
        break
    print(f"You entered: {user_input}")

# While loop with continue
count = 0
while count < 5:
    count += 1
    if count == 3:
        continue  # Skip this iteration
    print(count)  # 1 2 4 5
```

### Break and Continue

```python
# Break - exit the loop
for i in range(10):
    if i == 5:
        break  # Exit loop
    print(i)  # 0 1 2 3 4

# Continue - skip to next iteration
for i in range(5):
    if i == 2:
        continue  # Skip this iteration
    print(i)  # 0 1 3 4
```

---

## Classes & OOP

Object-Oriented Programming helps organize code.

### Basic Class

```python
class Car:
    """A class representing a car"""
    
    # Constructor (runs when object is created)
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    
    # Methods (functions in a class)
    def describe(self):
        return f"{self.year} {self.brand} {self.model}"
    
    def age(self):
        current_year = 2024
        return current_year - self.year

# Create objects (instances)
car1 = Car("Toyota", "Camry", 2020)
car2 = Car("Honda", "Civic", 2022)

# Access attributes
print(car1.brand)  # Toyota
print(car1.model)  # Camry

# Call methods
print(car1.describe())  # 2020 Toyota Camry
print(car1.age())  # 4
```

### Class Attributes vs Instance Attributes

```python
class Dog:
    species = "Canis familiaris"  # Class attribute (shared)
    
    def __init__(self, name, age):
        self.name = name  # Instance attribute (unique)
        self.age = age

dog1 = Dog("Rex", 3)
dog2 = Dog("Max", 5)

print(dog1.name)  # Rex
print(dog2.name)  # Max
print(dog1.species)  # Canis familiaris (same for all)
print(Dog.species)  # Access class attribute directly
```

### Inheritance

Create classes that inherit from others:

```python
# Parent class
class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        return f"{self.name} makes a sound"

# Child class
class Dog(Animal):
    def speak(self):
        return f"{self.name} barks"

class Cat(Animal):
    def speak(self):
        return f"{self.name} meows"

# Create objects
dog = Dog("Rex")
cat = Cat("Whiskers")

print(dog.speak())  # Rex barks
print(cat.speak())  # Whiskers meows
```

### Magic Methods

Special methods with double underscores:

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __str__(self):
        """String representation for print()"""
        return f"{self.name}, {self.age} years old"
    
    def __repr__(self):
        """Developer-friendly representation"""
        return f"Person('{self.name}', {self.age})"
    
    def __eq__(self, other):
        """Check equality"""
        return self.name == other.name and self.age == other.age
    
    def __lt__(self, other):
        """Less than comparison"""
        return self.age < other.age
    
    def __len__(self):
        """Length (arbitrary - here it's name length)"""
        return len(self.name)

person1 = Person("Alice", 25)
person2 = Person("Bob", 30)

print(person1)  # Alice, 25 years old
print(repr(person1))  # Person('Alice', 25)
print(person1 == person2)  # False
print(person1 < person2)  # True (Alice is younger)
print(len(person1))  # 5 (length of "Alice")
```

---

## File Handling

Read and write files:

```python
# Writing to a file
with open("example.txt", "w") as file:
    file.write("Hello, World!\n")
    file.write("This is line 2\n")

# Reading entire file
with open("example.txt", "r") as file:
    content = file.read()
    print(content)

# Reading line by line
with open("example.txt", "r") as file:
    for line in file:
        print(line.strip())

# Appending to a file
with open("example.txt", "a") as file:
    file.write("This is a new line\n")

# File modes:
# "r" - Read (default)
# "w" - Write (creates new, overwrites existing)
# "a" - Append (add to end)
# "x" - Create (fails if exists)
# "b" - Binary mode (e.g., "rb" for read binary)
```

---

## Error Handling

Handle errors gracefully:

```python
# Try-except
try:
    number = int("abc")  # This will raise an error
except ValueError:
    print("That's not a valid number!")

# Multiple exception types
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")
except TypeError:
    print("Type error occurred!")

# Generic exception (catch all - use sparingly)
try:
    # some code
    pass
except Exception as e:
    print(f"An error occurred: {e}")

# Try-except-else
try:
    number = int(input("Enter a number: "))
except ValueError:
    print("Invalid input!")
else:
    print(f"You entered: {number}")

# Try-except-finally
try:
    file = open("data.txt", "r")
    content = file.read()
except FileNotFoundError:
    print("File not found!")
finally:
    # Always runs
    if 'file' in locals():
        file.close()

# Raising exceptions
def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative!")
    return age

try:
    validate_age(-5)
except ValueError as e:
    print(f"Error: {e}")
```

---

## Projects

Build these projects to master Phase 1:

### Project 1: Calculator

```python
def calculator():
    """Simple calculator"""
    print("=== Simple Calculator ===")
    
    num1 = float(input("Enter first number: "))
    operator = input("Enter operator (+, -, *, /): ")
    num2 = float(input("Enter second number: "))
    
    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        if num2 == 0:
            print("Error: Cannot divide by zero!")
            return
        result = num1 / num2
    else:
        print("Invalid operator!")
        return
    
    print(f"{num1} {operator} {num2} = {result}")

calculator()
```

### Project 2: Quiz App

```python
def quiz_game():
    """Simple quiz game"""
    questions = [
        {
            "question": "What is the capital of France?",
            "options": ["London", "Berlin", "Paris", "Madrid"],
            "correct": 2
        },
        {
            "question": "What is 5 + 3?",
            "options": ["6", "8", "10", "12"],
            "correct": 1
        },
        {
            "question": "What is the largest planet?",
            "options": ["Mars", "Saturn", "Jupiter", "Venus"],
            "correct": 2
        }
    ]
    
    score = 0
    
    for i, q in enumerate(questions):
        print(f"\nQuestion {i+1}: {q['question']}")
        for j, option in enumerate(q['options']):
            print(f"  {j+1}. {option}")
        
        answer = int(input("Your answer (1-4): ")) - 1
        
        if answer == q['correct']:
            print("✓ Correct!")
            score += 1
        else:
            print(f"✗ Wrong! The correct answer is {q['options'][q['correct']]}")
    
    print(f"\nYour final score: {score}/{len(questions)}")

quiz_game()
```

### Project 3: Todo CLI App

```python
def todo_app():
    """Simple todo list manager"""
    todos = []
    
    while True:
        print("\n=== Todo App ===")
        print("1. Add todo")
        print("2. View todos")
        print("3. Mark done")
        print("4. Delete todo")
        print("5. Exit")
        
        choice = input("Choose option (1-5): ")
        
        if choice == "1":
            todo = input("Enter todo: ")
            todos.append({"task": todo, "done": False})
            print("✓ Todo added!")
        
        elif choice == "2":
            if not todos:
                print("No todos yet!")
            else:
                for i, todo in enumerate(todos):
                    status = "✓" if todo["done"] else "○"
                    print(f"{i+1}. [{status}] {todo['task']}")
        
        elif choice == "3":
            if todos:
                num = int(input("Todo number to mark done: ")) - 1
                if 0 <= num < len(todos):
                    todos[num]["done"] = True
                    print("✓ Marked done!")
        
        elif choice == "4":
            if todos:
                num = int(input("Todo number to delete: ")) - 1
                if 0 <= num < len(todos):
                    todos.pop(num)
                    print("✓ Todo deleted!")
        
        elif choice == "5":
            print("Goodbye!")
            break

todo_app()
```

---

## Key Takeaways

✓ **Variables** store data  
✓ **Data types** determine what you can do with data  
✓ **Operators** perform operations on data  
✓ **Control flow** makes decisions with if/else  
✓ **Functions** let you reuse code  
✓ **Data structures** organize collections of data  
✓ **Loops** repeat code  
✓ **Classes** organize code into objects  
✓ **File handling** saves/reads data  
✓ **Error handling** makes code robust  

---

## Practice Exercises

### Easy
1. Write a function that converts Fahrenheit to Celsius
2. Write a program that checks if a number is prime
3. Write a function that reverses a string

### Medium
1. Create a function that finds duplicates in a list
2. Write a program that counts word frequency in a text
3. Create a simple password validator

### Hard
1. Write a function to solve the Fibonacci sequence
2. Create a class-based inventory system
3. Build a file-based note-taking app

---

## Next Steps

After mastering Phase 1:
- Run the three projects multiple times
- Modify them and add features
- Write code every day
- Join communities (Reddit r/learnprogramming, Python Discord)

**You're not done until you can write these projects WITHOUT looking at examples.**

Good luck! 🚀
