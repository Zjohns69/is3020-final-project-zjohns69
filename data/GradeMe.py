import json
import os

# File name
DATA_FILE = "grademe_data.json"


def load_data():
    """Loads course and grade data from a JSON file.

    Returns an empty dictionary if the file does not exist or is incorrect.
    """
    if not os.path.exists(DATA_FILE):
        return {}

    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError):
        print("\n[Warning] Could not load saved data. Starting fresh.")
        return {}


def save_data(data):
    """Saves the current courses and grades dictionary to a JSON file."""
    try:
        with open(DATA_FILE, "w") as file:
            json.dump(data, file, indent=4)
        print("\n✔ Data successfully saved!")
    except IOError:
        print("\n[Error] Failed to write data to file.")


def get_letter_grade(percentage):
    """Converts a numerical percentage into a standard letter grade."""
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"


def add_course(data):
    """Prompts the user to create a new course profile."""
    print("\n--- Add a New Course ---")
    course_name = input("Enter Course Name (e.g., IS 3020): ").strip().upper()

    if not course_name:
        print("[Error] Course name cannot be empty.")
        return

    if course_name in data:
        print(f"[Notice] {course_name} already exists.")
        return

    # an empty list for assignments in this course
    data[course_name] = []
    print(f"✔ Course '{course_name}' created successfully!")
    save_data(data)


def add_assignment(data):
    """Adds an assignment with points earned and points possible to a course."""
    if not data:
        print("\n[Notice] No courses found. Please add a course first.")
        return

    print("\n--- Available Courses ---")
    courses = list(data.keys())
    for index, course in enumerate(courses, 1):
        print(f"{index}. {course}")

    # course selection
    try:
        choice = int(input("\nSelect Course Number: "))
        if choice < 1 or choice > len(courses):
            print("[Error] Invalid course selection.")
            return
        selected_course = courses[choice - 1]
    except ValueError:
        print("[Error] Please enter a valid number.")
        return

    # assignment details
    title = input("Enter Assignment Name (e.g., Exam 1): ").strip()
    if not title:
        print("[Error] Assignment name cannot be empty.")
        return

    # validation for points
    try:
        score = float(input("Enter Points Earned: "))
        possible = float(input("Enter Total Points Possible: "))

        if score < 0 or possible <= 0:
            print("[Error] Points must be positive, and possible points must be greater than 0.")
            return
    except ValueError:
        print("[Error] Invalid entry. Please enter numbers for points.")
        return

    # assignment record dictionary
    assignment_record = {
        "title": title,
        "score": score,
        "possible": possible
    }
    data[selected_course].append(assignment_record)
    print(f"✔ Added '{title}' to {selected_course}!")
    save_data(data)


def view_grades(data):
    """Displays assignments, totals, percentage, and letter grade for each course."""
    if not data:
        print("\n[Notice] No courses found. Add a course and assignments first.")
        return

    print("\n~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("         YOUR ACADEMIC SUMMARY      ")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

    for course_name, assignments in data.items():
        print(f"\n📘 Course: {course_name}")

        if not assignments:
            print("   No assignments recorded yet.")
            continue

        total_earned = 0.0
        total_possible = 0.0

        for item in assignments:
            print(f"   • {item['title']}: {item['score']} / {item['possible']}")
            total_earned += item['score']
            total_possible += item['possible']

        if total_possible > 0:
            percentage = (total_earned / total_possible) * 100
            letter = get_letter_grade(percentage)
            print(f"   ---------------------------------")
            print(f"   Total: {total_earned:.1f} / {total_possible:.1f}")
            print(f"   Current Average: {percentage:.2f}% ({letter})")


def predict_what_if(data):
    """Calculates a predicted final grade based on a hypothetical upcoming assignment."""
    if not data:
        print("\n[Notice] No courses found. Add a course first.")
        return

    print("\n--- What-If Grade Predictor ---")
    courses = list(data.keys())
    for index, course in enumerate(courses, 1):
        print(f"{index}. {course}")

    try:
        choice = int(input("\nSelect Course Number: "))
        if choice < 1 or choice > len(courses):
            print("[Error] Invalid course selection.")
            return
        selected_course = courses[choice - 1]
    except ValueError:
        print("[Error] Please enter a valid number.")
        return

    assignments = data[selected_course]

    # Will calculate current totals
    current_earned = sum(item['score'] for item in assignments)
    current_possible = sum(item['possible'] for item in assignments)

    if current_possible == 0:
        print(f"\n[Notice] No past assignments found for {selected_course}. Add real grades first!")
        return

    current_pct = (current_earned / current_possible) * 100
    print(f"\nYour current standing in {selected_course}: {current_pct:.2f}% ({get_letter_grade(current_pct)})")

    # Prompt for hypothetical values
    try:
        hypo_score = float(input("Enter hypothetical score on upcoming test/assignment: "))
        hypo_possible = float(input("Enter total points possible for that test: "))

        if hypo_score < 0 or hypo_possible <= 0:
            print("[Error] Points must be positive, and possible points must be greater than 0.")
            return
    except ValueError:
        print("[Error] Invalid input. Please enter numeric values.")
        return

    # Calculate predicts new standing
    new_earned = current_earned + hypo_score
    new_possible = current_possible + hypo_possible
    new_pct = (new_earned / new_possible) * 100
    new_letter = get_letter_grade(new_pct)

    print("\n------------------------------------")
    print(f"PREDICTED RESULT FOR {selected_course}:")
    print(f"New Total Points: {new_earned:.1f} / {new_possible:.1f}")
    print(f"Predicted Grade:  {new_pct:.2f}% ({new_letter})")
    print("------------------------------------")


def display_menu():
    """Prints the main user interface menu options."""
    print("\n~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("         GRADEME ACADEMIC MANAGER   ")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("1. Add a New Course")
    print("2. Add an Assignment")
    print("3. View Courses & Current Grades")
    print("4. Run 'What-If' Grade Prediction")
    print("5. Exit Program")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")


def main():
    """Main control loop for the terminal application."""
    # Load data on startup
    course_data = load_data()

    while True:
        display_menu()
        user_choice = input("Enter choice (1-5): ").strip()

        if user_choice == "1":
            add_course(course_data)
        elif user_choice == "2":
            add_assignment(course_data)
        elif user_choice == "3":
            view_grades(course_data)
        elif user_choice == "4":
            predict_what_if(course_data)
        elif user_choice == "5":
            print("\nSaving and exiting GradeMe. Goodbye!")
            save_data(course_data)
            break
        else:
            print("\n[Error] Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()

