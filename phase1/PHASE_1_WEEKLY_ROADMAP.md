# Phase 1: Week-by-Week Learning Path

Follow this path to master Python fundamentals in 2-4 weeks.

---

## Week 1: Foundations

### Day 1-2: Basics & Setup
**Learn:**
- What is Python?
- Installation & your first program
- Variables and basic data types
- String operations

**Practice:**
- Create variables with different data types
- Experiment with string methods
- Print formatted strings using f-strings

**Exercise:**
```python
# Exercise: Create a program that
# 1. Gets your name and age
# 2. Calculates your birth year
# 3. Prints a formatted message

name = input("What's your name? ")
age = int(input("How old are you? "))
birth_year = 2024 - age
print(f"Hi {name}, you were born around {birth_year}")
```

### Day 3-4: Numbers & Operators
**Learn:**
- Integers and floats
- Arithmetic operators
- Comparison operators
- Order of operations

**Practice:**
- Solve math problems using Python
- Compare values
- Work with different number types

**Exercise:**
```python
# Exercise: Simple math operations
# 1. Calculate total cost with tax (15%)
price = 100
tax_rate = 0.15
total = price * (1 + tax_rate)
print(f"Total with tax: ${total}")

# 2. Check if a number is even
number = 7
if number % 2 == 0:
    print("Even")
else:
    print("Odd")
```

### Day 5-7: Control Flow (If-Else)
**Learn:**
- if statements
- if-else statements
- if-elif-else chains
- Nested conditions

**Practice:**
- Build decision-making programs
- Create multiple conditions
- Test your logic

**Challenge:**
```python
# Grade Calculator
score = int(input("Enter your score: "))

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Your grade is: {grade}")
```

**Status Check:** By end of Week 1, you should feel comfortable:
- Creating variables and using different data types
- Using string operations and formatting
- Performing arithmetic and comparisons
- Writing if-else decision structures

---

## Week 2: Collections & Functions

### Day 1-2: Lists
**Learn:**
- Creating and accessing lists
- Modifying lists (append, insert, remove)
- List methods
- List slicing

**Practice:**
- Create lists and manipulate them
- Use list methods
- Understand indexing (0-based)

**Exercise:**
```python
# Exercise: List operations
fruits = ["apple", "banana", "cherry"]

# Add to end
fruits.append("date")

# Insert at position
fruits.insert(1, "blueberry")

# Remove by value
fruits.remove("apple")

# Print all
for fruit in fruits:
    print(fruit)

# Print with index
for i, fruit in enumerate(fruits):
    print(f"{i}: {fruit}")
```

### Day 3-4: For Loops
**Learn:**
- For loops with lists
- For loops with range
- break and continue
- Loop patterns

**Practice:**
- Loop through lists
- Use loops to repeat tasks
- Control loop flow with break/continue

**Exercise:**
```python
# Exercise 1: Count to 10
for i in range(1, 11):
    print(i)

# Exercise 2: Loop through list
numbers = [1, 2, 3, 4, 5]
for num in numbers:
    if num % 2 == 0:
        print(f"{num} is even")
    else:
        print(f"{num} is odd")

# Exercise 3: Find first even number
for num in [1, 3, 5, 7, 8, 9]:
    if num % 2 == 0:
        print(f"Found: {num}")
        break
```

### Day 5-6: Functions
**Learn:**
- Defining functions
- Function parameters
- Return values
- Default parameters

**Practice:**
- Create reusable functions
- Use parameters and return values
- Understand function scope

**Exercise:**
```python
# Exercise 1: Simple function
def greet(name):
    return f"Hello, {name}!"

print(greet("Alice"))

# Exercise 2: Function with calculation
def calculate_area(length, width):
    return length * width

area = calculate_area(5, 3)
print(f"Area: {area}")

# Exercise 3: Function with default parameter
def introduce(name, age=25):
    return f"{name} is {age} years old"

print(introduce("Bob"))
print(introduce("Alice", 30))
```

### Day 7: Dictionaries
**Learn:**
- Creating dictionaries
- Accessing values
- Modifying dictionaries
- Dictionary methods

**Practice:**
- Create and manipulate dictionaries
- Access key-value pairs
- Loop through dictionaries

**Exercise:**
```python
# Exercise: Dictionary operations
person = {
    "name": "Alice",
    "age": 25,
    "city": "NYC",
    "email": "alice@example.com"
}

# Access
print(person["name"])  # Alice

# Modify
person["age"] = 26
person["phone"] = "123-456-7890"

# Loop
for key, value in person.items():
    print(f"{key}: {value}")

# Check existence
if "email" in person:
    print("Has email")
```

**Status Check:** By end of Week 2, you should feel comfortable:
- Creating and manipulating lists
- Using for loops effectively
- Writing and calling functions
- Working with dictionaries

---

## Week 3: Advanced Basics

### Day 1-2: While Loops & Error Handling
**Learn:**
- While loops
- Break and continue in while loops
- Try-except basics
- Common exceptions

**Practice:**
- Create loops that respond to conditions
- Handle errors gracefully
- Validate user input

**Exercise:**
```python
# Exercise 1: While loop with user input
count = 0
while count < 5:
    print(count)
    count += 1

# Exercise 2: Loop until user exits
while True:
    command = input("Enter command (q to quit): ")
    if command == "q":
        break
    print(f"You entered: {command}")

# Exercise 3: Handle errors
try:
    age = int(input("Enter your age: "))
    if age < 0:
        print("Invalid age!")
except ValueError:
    print("Please enter a valid number!")
```

### Day 3-4: File Handling
**Learn:**
- Opening and closing files
- Reading files
- Writing to files
- Using with statement

**Practice:**
- Create and read files
- Write data to files
- Use proper file handling

**Exercise:**
```python
# Exercise 1: Write to file
with open("message.txt", "w") as f:
    f.write("Hello, World!\n")
    f.write("This is line 2\n")

# Exercise 2: Read from file
with open("message.txt", "r") as f:
    content = f.read()
    print(content)

# Exercise 3: Read line by line
with open("message.txt", "r") as f:
    for line in f:
        print(line.strip())

# Exercise 4: Append to file
with open("message.txt", "a") as f:
    f.write("New line added\n")
```

### Day 5-7: Mini Projects & Review
**Build:**
- **Project 1:** Calculator (from projects list)
- **Project 2:** Quiz App (from projects list)

**Practice:**
```python
# Run the provided projects:
# python project_1_calculator.py
# python project_2_quiz.py
```

---

## Week 4: Object-Oriented Programming & Mastery

### Day 1-2: Classes & Objects
**Learn:**
- Creating classes
- Instance attributes
- Methods
- `__init__` constructor

**Practice:**
- Create your own classes
- Understand objects and attributes
- Write class methods

**Exercise:**
```python
# Exercise: Create a Person class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def introduce(self):
        return f"Hi, I'm {self.name} and I'm {self.age}"
    
    def get_year_of_birth(self):
        return 2024 - self.age

person = Person("Alice", 25)
print(person.introduce())
print(f"Born in: {person.get_year_of_birth()}")
```

### Day 3-4: Advanced Class Concepts
**Learn:**
- Class attributes vs instance attributes
- Inheritance
- String representation (`__str__`)
- Special methods

**Practice:**
- Build class hierarchies
- Use inheritance
- Understand polymorphism

**Exercise:**
```python
# Exercise: Create an inheritance hierarchy
class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        return "Some sound"

class Dog(Animal):
    def speak(self):
        return f"{self.name} says: Woof!"

class Cat(Animal):
    def speak(self):
        return f"{self.name} says: Meow!"

dog = Dog("Rex")
cat = Cat("Whiskers")
print(dog.speak())
print(cat.speak())
```

### Day 5-6: Complete Mastery Projects
**Build:**
- **Project 3:** Todo App (from projects list)

Run all three projects and modify them:
```python
# python project_3_todo_app.py
```

### Day 7: Assessment & Wrap-up

**Complete the Challenge Project:**

```python
# Create a BankAccount system with:
# 1. Deposit method
# 2. Withdraw method  
# 3. Check balance
# 4. Transaction history

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.history = []
    
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.history.append(f"Deposit: +${amount}")
        else:
            print("Deposit amount must be positive")
    
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            self.history.append(f"Withdraw: -${amount}")
        else:
            print("Insufficient funds")
    
    def show_balance(self):
        return f"Balance: ${self.balance}"
    
    def show_history(self):
        for transaction in self.history:
            print(transaction)

# Test
account = BankAccount("Alice", 1000)
account.deposit(500)
account.withdraw(200)
print(account.show_balance())
account.show_history()
```

---

## Assessment: Are You Ready for Phase 2?

Check if you can do these WITHOUT looking at references:

**Basic:**
- [ ] Create variables of all basic types
- [ ] Use if-elif-else statements
- [ ] Write simple functions with parameters and returns
- [ ] Create and manipulate lists
- [ ] Loop through collections

**Intermediate:**
- [ ] Create dictionaries and access values
- [ ] Use for and while loops effectively
- [ ] Write functions with multiple parameters
- [ ] Handle basic errors with try-except
- [ ] Read and write files

**Advanced:**
- [ ] Create classes with methods
- [ ] Use inheritance
- [ ] Understand class vs instance attributes
- [ ] Build mini-applications (calculator, quiz, todo)
- [ ] Write clean, readable code

---

## If You Struggle

**Topic:** Variables & Data Types  
→ Go back to: PHASE_1_PYTHON_MASTERY.md section "Variables & Data Types"  
→ Practice: Run `python practice_exercises.py` (exercises 1-3)

**Topic:** Functions  
→ Go back to: PHASE_1_PYTHON_MASTERY.md section "Functions"  
→ Practice: Write 5 different functions and test them

**Topic:** Lists & Dictionaries  
→ Go back to: PHASE_1_PYTHON_MASTERY.md section "Data Structures"  
→ Practice: Create a program using both

**Topic:** Classes & OOP  
→ Go back to: PHASE_1_PYTHON_MASTERY.md section "Classes & OOP"  
→ Practice: Run `python practice_exercises.py` (exercises 8-9)

---

## Tips for Success

1. **Code Every Day** - Even 15 minutes is better than nothing
2. **Build Projects** - Don't just watch tutorials
3. **Experiment** - Try to break your code and fix it
4. **Read Others' Code** - See how experienced programmers do it
5. **Debug Intentionally** - Use print statements to understand flow
6. **Take Notes** - Write down concepts in your own words
7. **Join Communities** - Share your work and get feedback
8. **Practice, Practice, Practice** - Repetition is key

---

## Resources for This Week

- **Quick Reference:** PYTHON_QUICK_REFERENCE.md (use constantly!)
- **Practice Exercises:** practice_exercises.py (interactive menu)
- **Projects:** project_*.py files
- **Detailed Guide:** PHASE_1_PYTHON_MASTERY.md
- **Python Docs:** https://docs.python.org/3/

---

## After Phase 1

Once you've completed ALL projects and can code them from memory, move to **Phase 2: Web Fundamentals** (HTML/CSS).

You're almost there! 🚀
