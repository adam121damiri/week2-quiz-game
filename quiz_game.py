"""The QuizGame class: manages the menu, the quizzes and the best score."""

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


class QuizGame:
    """The whole quiz game: menu, quiz list and best score."""

    def __init__(self):
        self.quizzes = get_default_quizzes()  # list of Quiz
        self.best_score = None  # None means no game has been played yet

    # ---------- Input handling ----------

    def read_number(self, prompt, min_value, max_value):
        """Ask until the user types a whole number between min_value and max_value.

        KeyboardInterrupt (Ctrl+C) and EOFError are not caught here;
        main.py decides how to exit safely.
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

    def read_text(self, prompt):
        """Ask until the user types some text that is not empty."""
        while True:
            text = input(prompt).strip()
            if text == "":
                print(" Input is empty. Please type something.")
                continue
            return text

    # ---------- Menu ----------

    def show_menu(self):
        """Print the main menu."""
        print()
        print(LINE)
        print(" Sports Quiz Game")
        print(LINE)
        for number, item in enumerate(MENU_ITEMS, start=1):
            print(f" {number}. {item}")
        print(LINE)

    def run(self):
        """Main loop: show the menu and run the chosen feature."""
        while True:
            self.show_menu()
            choice = self.read_number(" Choose: ", 1, len(MENU_ITEMS))

            if choice == 1:
                self.play_quiz()
            elif choice == 2:
                self.add_quiz()
            elif choice == 3:
                self.show_quiz_list()
            elif choice == 4:
                self.show_score()
            elif choice == 5:
                print(" Goodbye!")
                break

    # ---------- Features ----------

    def play_quiz(self):
        """Ask every quiz one by one, show the result and update the best score."""
        if not self.quizzes:
            print(" There are no quizzes yet. Add a quiz first.")
            return

        total = len(self.quizzes)
        correct = 0
        print(f"\n Let's start! There are {total} questions.")

        for number, quiz in enumerate(self.quizzes, start=1):
            quiz.show(number)
            user_answer = self.read_number(" Your answer: ", 1, NUM_CHOICES)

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
        self.update_best_score(score)

    def update_best_score(self, new_score):
        """Keep the higher score as the best score."""
        if self.best_score is None or new_score > self.best_score:
            self.best_score = new_score
            print(f" New best score: {new_score} points!")

    def add_quiz(self):
        """Ask for a new question, 4 choices and the answer, then add it."""
        print("\n Add a new quiz.")
        question = self.read_text(" Question: ")

        choices = []
        for number in range(1, NUM_CHOICES + 1):
            choices.append(self.read_text(f" Choice {number}: "))

        answer = self.read_number(f" Answer number (1-{NUM_CHOICES}): ", 1, NUM_CHOICES)

        self.quizzes.append(Quiz(question, choices, answer))
        print(f" Quiz added! There are now {len(self.quizzes)} quizzes.")

    def show_quiz_list(self):
        """Print every saved quiz with its correct answer."""
        if not self.quizzes:
            print(" There are no quizzes yet. Add a quiz first.")
            return

        print(f"\n Quiz List ({len(self.quizzes)} quizzes)")
        print(LINE)
        for number, quiz in enumerate(self.quizzes, start=1):
            print(f" {number}. {quiz.question}")
            print(f"    Answer: {quiz.answer}) {quiz.correct_choice()}")
        print(LINE)

    def show_score(self):
        """Print the best score, or a message if no game was played yet."""
        if self.best_score is None:
            print(" No quiz has been played yet. Play a quiz first!")
        else:
            print(f" Best score: {self.best_score} points")
