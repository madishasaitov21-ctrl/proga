#!/usr/bin/env python3
"""
Project 3: Todo CLI App
Learn: lists, dictionaries, file handling, loops, functions
"""

import json
import os
from datetime import datetime

TODO_FILE = "todos.json"


def load_todos():
    """Load todos from JSON file"""
    if os.path.exists(TODO_FILE):
        try:
            with open(TODO_FILE, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []
    return []


def save_todos(todos):
    """Save todos to JSON file"""
    with open(TODO_FILE, "w") as file:
        json.dump(todos, file, indent=2)


def display_menu():
    """Display main menu"""
    print("\n" + "=" * 50)
    print("            TODO APP")
    print("=" * 50)
    print("\n1. Add todo")
    print("2. View all todos")
    print("3. Mark todo as done")
    print("4. Delete todo")
    print("5. View stats")
    print("6. Clear all todos")
    print("7. Exit")
    print("\n" + "=" * 50)


def add_todo(todos):
    """Add a new todo"""
    task = input("\nEnter task description: ").strip()
    
    if not task:
        print("❌ Task cannot be empty!")
        return
    
    priority = input("Priority (high/medium/low) [default: medium]: ").strip().lower()
    if priority not in ["high", "medium", "low"]:
        priority = "medium"
    
    todo = {
        "task": task,
        "done": False,
        "priority": priority,
        "created": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    todos.append(todo)
    save_todos(todos)
    print(f"✓ Todo added! Total todos: {len(todos)}")


def view_todos(todos):
    """View all todos"""
    if not todos:
        print("\n✨ No todos yet! Start by adding one.")
        return
    
    print("\n" + "─" * 50)
    print("YOUR TODOS:")
    print("─" * 50)
    
    for i, todo in enumerate(todos, 1):
        status = "✓" if todo["done"] else "○"
        priority_icon = {
            "high": "🔴",
            "medium": "🟡",
            "low": "🟢"
        }
        
        icon = priority_icon.get(todo.get("priority", "medium"), "🟡")
        text_style = "DONE" if todo["done"] else "PENDING"
        
        print(f"\n{i}. [{status}] {todo['task']}")
        print(f"   Priority: {icon} {todo.get('priority', 'medium')}")
        print(f"   Status: {text_style}")
        print(f"   Created: {todo.get('created', 'Unknown')}")


def mark_done(todos):
    """Mark a todo as done"""
    if not todos:
        print("\n❌ No todos to mark!")
        return
    
    view_todos(todos)
    
    try:
        num = int(input("\nEnter todo number to mark done: "))
        if 1 <= num <= len(todos):
            todos[num - 1]["done"] = True
            save_todos(todos)
            print(f"✓ Todo marked as done!")
        else:
            print("❌ Invalid number!")
    except ValueError:
        print("❌ Please enter a valid number!")


def delete_todo(todos):
    """Delete a todo"""
    if not todos:
        print("\n❌ No todos to delete!")
        return
    
    view_todos(todos)
    
    try:
        num = int(input("\nEnter todo number to delete: "))
        if 1 <= num <= len(todos):
            deleted = todos.pop(num - 1)
            save_todos(todos)
            print(f"✓ Deleted: {deleted['task']}")
        else:
            print("❌ Invalid number!")
    except ValueError:
        print("❌ Please enter a valid number!")


def view_stats(todos):
    """View statistics"""
    print("\n" + "─" * 50)
    print("TODO STATISTICS:")
    print("─" * 50)
    
    total = len(todos)
    done = sum(1 for todo in todos if todo["done"])
    pending = total - done
    
    print(f"Total todos: {total}")
    print(f"Completed: {done}")
    print(f"Pending: {pending}")
    
    if total > 0:
        percentage = (done / total) * 100
        print(f"Completion rate: {percentage:.1f}%")
    
    # High priority todos
    high_priority = [todo for todo in todos if todo.get("priority") == "high" and not todo["done"]]
    if high_priority:
        print(f"\n⚠️ High priority pending tasks: {len(high_priority)}")
        for todo in high_priority:
            print(f"   • {todo['task']}")


def clear_all(todos):
    """Clear all todos"""
    if not todos:
        print("\n✨ No todos to clear!")
        return
    
    confirm = input("\n⚠️ Are you sure you want to delete ALL todos? (yes/no): ").lower()
    if confirm == "yes":
        todos.clear()
        save_todos(todos)
        print("✓ All todos cleared!")
    else:
        print("Cancelled!")


def main():
    """Main application loop"""
    print("=" * 50)
    print("      WELCOME TO TODO APP")
    print("=" * 50)
    
    todos = load_todos()
    
    if todos:
        print(f"\n✓ Loaded {len(todos)} todos from file")
    
    while True:
        display_menu()
        choice = input("Choose option (1-7): ").strip()
        
        if choice == "1":
            add_todo(todos)
        
        elif choice == "2":
            view_todos(todos)
        
        elif choice == "3":
            mark_done(todos)
        
        elif choice == "4":
            delete_todo(todos)
        
        elif choice == "5":
            view_stats(todos)
        
        elif choice == "6":
            clear_all(todos)
        
        elif choice == "7":
            print("\n✓ Goodbye! Keep being productive! 🚀\n")
            break
        
        else:
            print("❌ Invalid option! Please choose 1-7.")


if __name__ == "__main__":
    main()
