#!/usr/bin/env python3
"""
Project 2: Quiz Game
Learn: lists, dictionaries, loops, functions, string formatting
"""

def quiz_game():
    """Interactive quiz game with scoring"""
    
    # Define questions as list of dictionaries
    questions = [
        {
            "question": "What is the capital of France?",
            "options": ["London", "Berlin", "Paris", "Madrid"],
            "correct": 2  # Index 2 = Paris
        },
        {
            "question": "What is 5 + 3?",
            "options": ["6", "8", "10", "12"],
            "correct": 1  # Index 1 = 8
        },
        {
            "question": "What is the largest planet in our solar system?",
            "options": ["Mars", "Saturn", "Jupiter", "Venus"],
            "correct": 2  # Index 2 = Jupiter
        },
        {
            "question": "Which element has the chemical symbol 'Au'?",
            "options": ["Silver", "Gold", "Aluminum", "Argon"],
            "correct": 1  # Index 1 = Gold
        },
        {
            "question": "In what year did the Titanic sink?",
            "options": ["1912", "1905", "1920", "1898"],
            "correct": 0  # Index 0 = 1912
        }
    ]
    
    print("=" * 50)
    print("          WELCOME TO THE QUIZ GAME!")
    print("=" * 50)
    print(f"\nTotal questions: {len(questions)}")
    print("Choose the correct answer by entering 1, 2, 3, or 4\n")
    
    score = 0
    results = []
    
    # Loop through each question
    for i, question in enumerate(questions):
        print(f"\n{'─' * 50}")
        print(f"Question {i+1}/{len(questions)}: {question['question']}")
        print(f"{'─' * 50}")
        
        # Display options
        for j, option in enumerate(question['options']):
            print(f"  {j+1}. {option}")
        
        # Get user answer
        try:
            answer = int(input("\nYour answer (1-4): "))
            
            # Validate input
            if answer < 1 or answer > 4:
                print("❌ Invalid input! Please enter 1, 2, 3, or 4.")
                continue
            
            # Convert to index (subtract 1 since lists are 0-indexed)
            answer_index = answer - 1
            correct_index = question['correct']
            
            # Check if answer is correct
            is_correct = answer_index == correct_index
            
            if is_correct:
                print(f"✓ Correct! The answer is: {question['options'][correct_index]}")
                score += 1
                results.append(True)
            else:
                print(f"✗ Wrong! The correct answer is: {question['options'][correct_index]}")
                results.append(False)
        
        except ValueError:
            print("❌ Invalid input! Please enter a number.")
            continue
    
    # Display final results
    print(f"\n{'═' * 50}")
    print(f"           QUIZ COMPLETED!")
    print(f"{'═' * 50}")
    print(f"\nYour Score: {score}/{len(questions)}")
    percentage = (score / len(questions)) * 100
    print(f"Percentage: {percentage:.1f}%")
    
    # Display grade
    if percentage == 100:
        grade = "A+ - Perfect!"
    elif percentage >= 90:
        grade = "A - Excellent!"
    elif percentage >= 80:
        grade = "B - Good!"
    elif percentage >= 70:
        grade = "C - Fair"
    elif percentage >= 60:
        grade = "D - Passing"
    else:
        grade = "F - Try again"
    
    print(f"Grade: {grade}")
    
    # Show detailed results
    print(f"\n{'─' * 50}")
    print("Detailed Results:")
    print(f"{'─' * 50}")
    for i, result in enumerate(results):
        status = "✓ Correct" if result else "✗ Wrong"
        print(f"Question {i+1}: {status}")
    
    print(f"{'═' * 50}\n")


def custom_quiz():
    """Create your own quiz"""
    print("\n" + "=" * 50)
    print("         CREATE YOUR OWN QUIZ")
    print("=" * 50)
    
    questions = []
    num_questions = int(input("\nHow many questions do you want to add? "))
    
    for i in range(num_questions):
        print(f"\n{'─' * 50}")
        print(f"Question {i+1}:")
        question_text = input("Enter question: ")
        
        options = []
        for j in range(4):
            option = input(f"  Option {j+1}: ")
            options.append(option)
        
        correct = int(input("Which option is correct? (1-4): ")) - 1
        
        questions.append({
            "question": question_text,
            "options": options,
            "correct": correct
        })
    
    print("\n✓ Quiz created! Now let's play!\n")
    
    # Play the custom quiz
    score = 0
    for i, question in enumerate(questions):
        print(f"\nQuestion {i+1}/{len(questions)}: {question['question']}")
        for j, option in enumerate(question['options']):
            print(f"  {j+1}. {option}")
        
        answer = int(input("Your answer (1-4): ")) - 1
        
        if answer == question['correct']:
            print("✓ Correct!")
            score += 1
        else:
            print(f"✗ Wrong! The correct answer is: {question['options'][question['correct']]}")
    
    print(f"\nFinal Score: {score}/{len(questions)}")


if __name__ == "__main__":
    print("Welcome to the Quiz Game!\n")
    print("1. Play built-in quiz")
    print("2. Create custom quiz")
    
    choice = input("\nChoose option (1 or 2): ")
    
    if choice == "1":
        quiz_game()
    elif choice == "2":
        custom_quiz()
    else:
        print("Invalid choice!")
