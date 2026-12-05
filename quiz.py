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

    def to_dict(self):
        """Return this quiz as a dict, ready to save as JSON."""
        return {
            "question": self.question,
            "choices": self.choices,
            "answer": self.answer,
        }

    @classmethod
    def from_dict(cls, data):
        """Make a Quiz from a dict loaded from JSON.

        Raises ValueError if the data does not have the right shape.
        """
        if not isinstance(data, dict):
            raise ValueError("a quiz must be a JSON object")

        question = data.get("question")
        choices = data.get("choices")
        answer = data.get("answer")

        if not isinstance(question, str) or question.strip() == "":
            raise ValueError("'question' must be text that is not empty")
        if (
            not isinstance(choices, list)
            or len(choices) != NUM_CHOICES
            or not all(isinstance(choice, str) for choice in choices)
        ):
            raise ValueError(f"'choices' must be a list of {NUM_CHOICES} texts")
        # bool is a kind of int in Python, so reject True/False on purpose
        if not isinstance(answer, int) or isinstance(answer, bool) or not 1 <= answer <= NUM_CHOICES:
            raise ValueError(f"'answer' must be a number from 1 to {NUM_CHOICES}")

        return cls(question, choices, answer)
