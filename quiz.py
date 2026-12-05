"""The Quiz class: one multiple-choice question."""

NUM_CHOICES = 4


class Quiz:
    """One quiz question with 4 choices.

    answer is the number of the correct choice, from 1 to 4
    (not 0 to 3), so it matches what the user types.
    """

    def __init__(self, question, choices, answer):
        self.question = question  # str
        self.choices = choices    # list of 4 str
        self.answer = answer      # int, 1 to 4

    def show(self, number=None):
        """Print the question and its numbered choices."""
        if number is None:
            print(f"\n Q. {self.question}")
        else:
            print(f"\n Q{number}. {self.question}")
        for index, choice in enumerate(self.choices, start=1):
            print(f"   {index}) {choice}")

    def is_correct(self, user_answer):
        """Return True if user_answer (1 to 4) is the right choice."""
        return user_answer == self.answer

    def correct_choice(self):
        """Return the text of the correct choice."""
        return self.choices[self.answer - 1]  # list index starts at 0
