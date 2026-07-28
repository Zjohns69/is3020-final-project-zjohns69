# GradeMe Academic Manager

def get_letter_grade(percentage):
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
    print("Add a New Course")
    course_name = input("Enter Course Name: ").strip().upper()

    if course_name in data:
        print("Course already exists.")
        return

    data[course_name] = []
    print("Course created!")


def add_assignment(data):
    if not data:
        print("No courses found. Add a course first.")
        return

    print("Available Courses:")
    courses = list(data.keys())
    for index, course in enumerate(courses, 1):
        print(f"{index}. {course}")

    choice = int(input("Select Course Number: "))
    selected_course = courses[choice - 1]

    title = input("Enter Assignment Name: ").strip()
    score = float(input("Enter Points Earned: "))
    possible = float(input("Enter Total Points Possible: "))

    assignment_record = {
        "title": title,
        "score": score,
        "possible": possible
    }
    data[selected_course].append(assignment_record)
    print("Assignment added!")


def view_grades(data):
    if not data:
        print("No courses found.")
        return

    print("YOUR ACADEMIC SUMMARY")
    for course_name, assignments in data.items():
        print(f"Course: {course_name}")

        total_earned = 0.0
        total_possible = 0.0

        for item in assignments:
            print(f" - {item['title']}: {item['score']} / {item['possible']}")
            total_earned += item['score']
            total_possible += item['possible']

        if total_possible > 0:
            percentage = (total_earned / total_possible) * 100
            letter = get_letter_grade(percentage)
            print(f"Current Average: {percentage:.2f}% ({letter})")


def predict_what_if(data):
    if not data:
        print("No courses found.")
        return

    print("What-If Grade Predictor")
    courses = list(data.keys())
    for index, course in enumerate(courses, 1):
        print(f"{index}. {course}")

    choice = int(input("Select Course Number: "))
    selected_course = courses[choice - 1]

    assignments = data[selected_course]

    current_earned = sum(item['score'] for item in assignments)
    current_possible = sum(item['possible'] for item in assignments)

    hypo_score = float(input("Enter hypothetical score: "))
    hypo_possible = float(input("Enter total points possible: "))

    new_earned = current_earned + hypo_score
    new_possible = current_possible + hypo_possible
    new_pct = (new_earned / new_possible) * 100
    new_letter = get_letter_grade(new_pct)

    print(f"Predicted Grade: {new_pct:.2f}% ({new_letter})")


def display_menu():
    print("GRADEME ACADEMIC MANAGER")
    print("1. Add a New Course")
    print("2. Add an Assignment")
    print("3. View Courses & Current Grades")
    print("4. Run 'What-If' Grade Prediction")
    print("5. Exit Program")


def main():
    course_data = {}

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
            print("Exiting GradeMe. Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()