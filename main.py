"""Sports Quiz Game - a quiz game that runs in the terminal."""

from quiz import NUM_CHOICES, Quiz
from quiz_data import get_default_quizzes

LINE = "=" * 40

MENU_ITEMS = [
    "Play Quiz",
    "Add Quiz",
    "Quiz List",
    "Check Score",
    "Exit",
]


def read_number(prompt, min_value, max_value):
    """Ask until the user types a whole number between min_value and max_value.

    KeyboardInterrupt (Ctrl+C) and EOFError are not caught here;
    the caller decides how to exit safely.
    """
    while True:
        text = input(prompt).strip()  # remove spaces before and after

        if text == "":
            print(" Input is empty. Please type a number.")
            continue

        try:
            number = int(text)
        except ValueError:
            print(f" Invalid input. Enter a number from {min_value} to {max_value}.")
            continue

        if number < min_value or number > max_value:
            print(f" Out of range. Enter a number from {min_value} to {max_value}.")
            continue

        return number


def read_text(prompt):
    """Ask until the user types some text that is not empty."""
    while True:
        text = input(prompt).strip()
        if text == "":
            print(" Input is empty. Please type something.")
            continue
        return text


def show_menu():
    """Print the main menu."""
    print()
    print(LINE)
    print(" Sports Quiz Game")
    print(LINE)
    for number, item in enumerate(MENU_ITEMS, start=1):
        print(f" {number}. {item}")
    print(LINE)


def play_quiz(quizzes):
    """Ask every quiz one by one and return the score (0 to 100).

    Returns None if there are no quizzes to play.
    """
    if not quizzes:
        print(" There are no quizzes yet. Add a quiz first.")
        return None

    total = len(quizzes)
    correct = 0
    print(f"\n Let's start! There are {total} questions.")

    for number, quiz in enumerate(quizzes, start=1):
        quiz.show(number)
        user_answer = read_number(" Your answer: ", 1, NUM_CHOICES)

        if quiz.is_correct(user_answer):
            print(" Correct!")
            correct += 1
        else:
            print(f" Wrong. The answer is {quiz.answer}) {quiz.correct_choice()}")

    score = round(correct / total * 100)
    print()
    print(LINE)
    print(f" Result: {correct} / {total} correct")
    print(f" Score : {score} points")
    print(LINE)
    return score


def add_quiz(quizzes):
    """Ask for a new question, 4 choices and the answer, then add it."""
    print("\n Add a new quiz.")
    question = read_text(" Question: ")

    choices = []
    for number in range(1, NUM_CHOICES + 1):
        choices.append(read_text(f" Choice {number}: "))

    answer = read_number(f" Answer number (1-{NUM_CHOICES}): ", 1, NUM_CHOICES)

    quizzes.append(Quiz(question, choices, answer))
    print(f" Quiz added! There are now {len(quizzes)} quizzes.")


def show_quiz_list(quizzes):
    """Print every saved quiz with its correct answer."""
    if not quizzes:
        print(" There are no quizzes yet. Add a quiz first.")
        return

    print(f"\n Quiz List ({len(quizzes)} quizzes)")
    print(LINE)
    for number, quiz in enumerate(quizzes, start=1):
        print(f" {number}. {quiz.question}")
        print(f"    Answer: {quiz.answer}) {quiz.correct_choice()}")
    print(LINE)


def update_best_score(best_score, new_score):
    """Return the higher of the two scores, and say if it is a new record."""
    if new_score is None:
        return best_score  # the game was not played
    if best_score is None or new_score > best_score:
        print(f" New best score: {new_score} points!")
        return new_score
    return best_score


def show_score(best_score):
    """Print the best score, or a message if no game was played yet."""
    if best_score is None:
        print(" No quiz has been played yet. Play a quiz first!")
    else:
        print(f" Best score: {best_score} points")


def run():
    """Main loop: show the menu and run the chosen feature."""
    quizzes = get_default_quizzes()
    best_score = None  # None means no game has been played yet

    while True:
        show_menu()
        choice = read_number(" Choose: ", 1, len(MENU_ITEMS))

        if choice == 1:
            score = play_quiz(quizzes)
            best_score = update_best_score(best_score, score)
        elif choice == 2:
            add_quiz(quizzes)
        elif choice == 3:
            show_quiz_list(quizzes)
        elif choice == 4:
            show_score(best_score)
        elif choice == 5:
            print(" Goodbye!")
            break


def main():
    try:
        run()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C or end of input: do not crash, exit safely.
        print("\n Input stopped. Exiting the program safely. Goodbye!")


if __name__ == "__main__":
    main()
