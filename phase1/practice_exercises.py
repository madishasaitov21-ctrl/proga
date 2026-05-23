#!/usr/bin/env python3
"""
Phase 1 Python Practice Exercises
Solve these to master Python basics
"""

# ============================================================================
# EASY EXERCISES
# ============================================================================

def exercise_1_fahrenheit_to_celsius():
    """Convert Fahrenheit to Celsius
    Formula: C = (F - 32) × 5/9
    """
    def convert(fahrenheit):
        celsius = (fahrenheit - 32) * 5/9
        return celsius
    
    # Test
    print(f"32°F = {convert(32):.2f}°C")  # Should be 0°C
    print(f"212°F = {convert(212):.2f}°C")  # Should be 100°C


def exercise_2_is_prime():
    """Check if a number is prime"""
    def is_prime(n):
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        
        for i in range(3, int(n**0.5) + 1, 2):
            if n % i == 0:
                return False
        return True
    
    # Test
    print(f"17 is prime: {is_prime(17)}")  # True
    print(f"20 is prime: {is_prime(20)}")  # False


def exercise_3_reverse_string():
    """Reverse a string"""
    def reverse(s):
        return s[::-1]
    
    # Test
    print(f"'hello' reversed: {reverse('hello')}")  # olleh


# ============================================================================
# MEDIUM EXERCISES
# ============================================================================

def exercise_4_find_duplicates():
    """Find duplicates in a list"""
    def find_duplicates(lst):
        seen = set()
        duplicates = set()
        
        for item in lst:
            if item in seen:
                duplicates.add(item)
            seen.add(item)
        
        return list(duplicates)
    
    # Test
    numbers = [1, 2, 2, 3, 4, 3, 5]
    print(f"Duplicates in {numbers}: {find_duplicates(numbers)}")  # [2, 3]


def exercise_5_word_frequency():
    """Count word frequency in a text"""
    def count_words(text):
        words = text.lower().split()
        frequency = {}
        
        for word in words:
            # Remove punctuation
            word = word.strip('.,!?;:')
            frequency[word] = frequency.get(word, 0) + 1
        
        return frequency
    
    # Test
    text = "hello world hello python python python"
    freq = count_words(text)
    print(f"Word frequency: {freq}")
    # {'hello': 2, 'world': 1, 'python': 3}


def exercise_6_password_validator():
    """Validate password strength"""
    def validate_password(password):
        issues = []
        
        if len(password) < 8:
            issues.append("Password must be at least 8 characters")
        
        if not any(c.isupper() for c in password):
            issues.append("Password must contain at least one uppercase letter")
        
        if not any(c.islower() for c in password):
            issues.append("Password must contain at least one lowercase letter")
        
        if not any(c.isdigit() for c in password):
            issues.append("Password must contain at least one digit")
        
        if not any(c in '!@#$%^&*' for c in password):
            issues.append("Password must contain at least one special character (!@#$%^&*)")
        
        return len(issues) == 0, issues
    
    # Test
    passwords = ["weak", "MyPass123", "MyPass123!"]
    for pwd in passwords:
        valid, issues = validate_password(pwd)
        print(f"\n'{pwd}':")
        if valid:
            print("  ✓ Strong password!")
        else:
            for issue in issues:
                print(f"  ✗ {issue}")


# ============================================================================
# HARD EXERCISES
# ============================================================================

def exercise_7_fibonacci():
    """Generate Fibonacci sequence"""
    def fibonacci(n):
        """Return first n Fibonacci numbers"""
        if n <= 0:
            return []
        elif n == 1:
            return [0]
        
        sequence = [0, 1]
        for i in range(2, n):
            sequence.append(sequence[i-1] + sequence[i-2])
        return sequence
    
    # Test
    print(f"First 10 Fibonacci numbers: {fibonacci(10)}")
    # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]


def exercise_8_inventory_system():
    """Class-based inventory system"""
    class Product:
        def __init__(self, name, price, quantity):
            self.name = name
            self.price = price
            self.quantity = quantity
        
        def __str__(self):
            return f"{self.name}: ${self.price} (qty: {self.quantity})"
        
        def total_value(self):
            return self.price * self.quantity
    
    class Inventory:
        def __init__(self):
            self.products = []
        
        def add_product(self, product):
            self.products.append(product)
        
        def total_inventory_value(self):
            return sum(p.total_value() for p in self.products)
        
        def display(self):
            for product in self.products:
                print(f"  {product}")
    
    # Test
    inv = Inventory()
    inv.add_product(Product("Laptop", 999.99, 5))
    inv.add_product(Product("Mouse", 29.99, 20))
    
    print("Inventory:")
    inv.display()
    print(f"Total value: ${inv.total_inventory_value():.2f}")


def exercise_9_file_based_notes():
    """File-based note-taking app"""
    class NotesApp:
        def __init__(self, filename="notes.txt"):
            self.filename = filename
        
        def add_note(self, note):
            with open(self.filename, "a") as f:
                f.write(note + "\n")
        
        def read_notes(self):
            try:
                with open(self.filename, "r") as f:
                    return f.readlines()
            except FileNotFoundError:
                return []
        
        def display_notes(self):
            notes = self.read_notes()
            if not notes:
                print("No notes yet!")
            else:
                print("Your notes:")
                for i, note in enumerate(notes, 1):
                    print(f"  {i}. {note.strip()}")
        
        def clear_notes(self):
            with open(self.filename, "w") as f:
                f.write("")
    
    # Test (commented out to avoid creating files)
    # notes_app = NotesApp("my_notes.txt")
    # notes_app.add_note("Learn Python")
    # notes_app.add_note("Practice coding daily")
    # notes_app.display_notes()
    
    print("NotesApp created (see code for usage)")


# ============================================================================
# BONUS CHALLENGES
# ============================================================================

def bonus_1_caesar_cipher():
    """Encrypt/decrypt using Caesar cipher"""
    def encrypt(text, shift):
        result = ""
        for char in text:
            if char.isalpha():
                ascii_offset = ord('A') if char.isupper() else ord('a')
                shifted = (ord(char) - ascii_offset + shift) % 26
                result += chr(shifted + ascii_offset)
            else:
                result += char
        return result
    
    def decrypt(text, shift):
        return encrypt(text, -shift)
    
    # Test
    message = "Hello World"
    encrypted = encrypt(message, 3)
    decrypted = decrypt(encrypted, 3)
    
    print(f"Original: {message}")
    print(f"Encrypted: {encrypted}")
    print(f"Decrypted: {decrypted}")


def bonus_2_list_operations():
    """Advanced list operations"""
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    
    # Filter even numbers
    even = [n for n in numbers if n % 2 == 0]
    print(f"Even numbers: {even}")
    
    # Square each number
    squared = [n**2 for n in numbers]
    print(f"Squared: {squared}")
    
    # Multiply lists
    pairs = [(n, n**2) for n in numbers if n % 2 == 0]
    print(f"Pairs: {pairs}")


def bonus_3_lambda_functions():
    """Using lambda with map, filter, sorted"""
    numbers = [5, 2, 8, 1, 9, 3]
    
    # Map - transform
    doubled = list(map(lambda x: x * 2, numbers))
    print(f"Doubled: {doubled}")
    
    # Filter - select
    greater_than_4 = list(filter(lambda x: x > 4, numbers))
    print(f"Greater than 4: {greater_than_4}")
    
    # Sorted
    sorted_desc = sorted(numbers, key=lambda x: x, reverse=True)
    print(f"Sorted descending: {sorted_desc}")


# ============================================================================
# INTERACTIVE PRACTICE SYSTEM
# ============================================================================

def practice_menu():
    """Interactive practice menu"""
    exercises = {
        "1": ("Fahrenheit to Celsius", exercise_1_fahrenheit_to_celsius),
        "2": ("Is Prime", exercise_2_is_prime),
        "3": ("Reverse String", exercise_3_reverse_string),
        "4": ("Find Duplicates", exercise_4_find_duplicates),
        "5": ("Word Frequency", exercise_5_word_frequency),
        "6": ("Password Validator", exercise_6_password_validator),
        "7": ("Fibonacci", exercise_7_fibonacci),
        "8": ("Inventory System", exercise_8_inventory_system),
        "9": ("File-based Notes", exercise_9_file_based_notes),
        "10": ("Caesar Cipher", bonus_1_caesar_cipher),
        "11": ("List Operations", bonus_2_list_operations),
        "12": ("Lambda Functions", bonus_3_lambda_functions),
    }
    
    print("=" * 50)
    print("  PYTHON PRACTICE EXERCISES")
    print("=" * 50)
    
    for key, (name, _) in exercises.items():
        difficulty = ""
        if int(key) <= 3:
            difficulty = " [EASY]"
        elif int(key) <= 6:
            difficulty = " [MEDIUM]"
        elif int(key) <= 9:
            difficulty = " [HARD]"
        else:
            difficulty = " [BONUS]"
        
        print(f"{key}. {name}{difficulty}")
    
    print("0. Exit")
    print("=" * 50)
    
    choice = input("\nChoose exercise (0-12): ")
    
    if choice == "0":
        print("Goodbye!")
        return False
    
    if choice in exercises:
        name, func = exercises[choice]
        print(f"\n{'─' * 50}")
        print(f"Exercise: {name}")
        print(f"{'─' * 50}\n")
        func()
    else:
        print("Invalid choice!")
    
    return True


if __name__ == "__main__":
    # Run interactive menu
    while practice_menu():
        input("\nPress Enter to continue...")
