import json
import random
import time

def load_questions(filename="questions.json"):
    """Loads quiz questions from a JSON file."""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            questions = json.load(f)
        return questions
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        return None
    except json.JSONDecodeError:
        print(f"Error: Could not decode the JSON from '{filename}'.")
        return None

def run_quiz(questions):
    """Administers the quiz and prints the final score."""
    if not questions:
        print("No questions were loaded, cannot run the quiz.")
        return

    score = 0
    total_questions = len(questions)
    random.shuffle(questions)

    print("--- Welcome to the General Knowledge Quiz! ---")
    print(f"You will be asked {total_questions} questions.\n")
    time.sleep(1)

    for i, q_data in enumerate(questions, 1):
        question = q_data.get("question")
        options = q_data.get("options")
        correct_answer = q_data.get("answer")

        if not all([question, options, correct_answer]) or len(options) != 4:
            print(f"Skipping malformed question {i}...")
            continue

        print(f"\n--- Question {i} of {total_questions} ---")
        print(question)
        
        option_map = {}
        for j, option in enumerate(options):
            letter = chr(ord('A') + j)
            print(f"  {letter}) {option}")
            option_map[letter] = option
        
        print("-" * 20)

        user_answer_letter = ""
        while user_answer_letter not in option_map:
            user_answer_letter = input("Your answer (A, B, C, D): ").strip().upper()
            if user_answer_letter not in option_map:
                print("Invalid choice. Please enter A, B, C, or D.")

        user_answer_text = option_map[user_answer_letter]
        
        if user_answer_text == correct_answer:
            print(f"\nCorrect! The answer was {correct_answer}.")
            score += 1
        else:
            print(f"\nWrong! The correct answer was: {correct_answer}")
        
        time.sleep(1)

    # --- End of Quiz ---
    print("\n" + "=" * 30)
    print("         Quiz Complete!         ")
    print("=" * 30)
    print(f"\nYour final score is: {score} out of {total_questions}")
    
    if total_questions > 0:
        percentage = (score / total_questions) * 100
        print(f"You scored {percentage:.2f}%")
    
    print("\nThanks for playing!")

def main():
    questions = load_questions("questions.json")
    if questions:
        run_quiz(questions)

if __name__ == "__main__":
    main()