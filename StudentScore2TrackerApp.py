scores = {}

def add_score():
    name = input("Enter student name: ")
    try:
        score = float(input("Enter score: "))
        scores[name] = score
        print(f"Added {name} with score {score}")
    except ValueError:
        print("Invalid details. Try again.")

def search_score():
    name = input("Enter student name: ")
    if name in scores:
        print(f"{name}'s score: {scores[name]}")
    else:
        print(f"{name} not found")

def calculate_average():
    if scores:
        avg = sum(scores.values()) / len(scores)
        print(f"Average score: {avg:.2f}")
    else:
        print("No scores to calculate")

def main():
    while True:
        print("\n--- Student Score Tracker ---")
        print("1. Add Score")
        print("2. Search Score")
        print("3. Average Score")
        print("4. Exit")
        choice = input("Choose: ")
        if choice == '1': add_score()
        elif choice == '2': search_score()
        elif choice == '3': calculate_average()
        elif choice == '4': break
        else: print("Invalid choice")

if __name__ == "__main__":
    main()

    



