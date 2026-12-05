# Sports Quiz Game

A multiple-choice quiz game about sports that runs in the terminal, written in Python.

## Project Overview

You choose a feature from a numbered menu. You can play the quiz, add your own questions, see the list of questions, and check your best score. Your quizzes and best score are saved to `state.json`, so they are still there after you close the program.

The project uses only Python and its standard library. It was built for Mission 2 (Week 2) to practice Python basics, classes, file input/output with JSON, and Git.

## Why Sports?

I chose sports because I enjoy watching and playing them, and almost everyone knows something about football, badminton or the Olympics. That makes the quiz fun to play with friends. It also let me add questions about Indonesia's own sports history, like our first Olympic gold medal in badminton.

## How to Run

Requirements: Python 3.10 or higher. No external libraries are needed.

```bash
git clone https://github.com/adam121damiri/week2-quiz-game.git
cd week2-quiz-game
python main.py
```

Choose a menu item by typing its number and pressing Enter.

## Features

| Menu | What it does |
|---|---|
| 1. Play Quiz | Asks every question one by one, says if each answer is correct, then shows the number correct and a score from 0 to 100. |
| 2. Add Quiz | Asks for a question, 4 choices and the answer number, then saves the new quiz. |
| 3. Quiz List | Shows all saved questions with their correct answers. |
| 4. Check Score | Shows the best score. It is updated when you get a higher score. |
| 5. Exit | Saves the data and closes the program. |

**Input and error handling**

- Spaces before and after the input are removed (` 1 ` works like `1`).
- Empty input, text such as `abc`, and numbers out of range show a message and ask again.
- Ctrl+C or the end of input does not crash the program. It saves the data and exits safely.
- If `state.json` is missing, the game starts with the 7 default quizzes.
- If `state.json` is broken, the game shows a message and restores the default quizzes.
- If there are no quizzes, or no game has been played yet, the game shows a message.

## File Structure

```
week2-quiz-game/
├── main.py         # Starting point: creates QuizGame, handles Ctrl+C safely
├── quiz.py         # Quiz class: one question (show, check answer, to/from dict)
├── quiz_game.py    # QuizGame class: menu, input, play/add/list/score, save/load
├── quiz_data.py    # The 7 default sports quizzes
├── state.json      # Saved data (created automatically, not tracked by Git)
├── .gitignore
└── README.md
```

**Classes**

- `Quiz`: one question.
  - Attributes: `question`, `choices`, `answer`.
  - Methods: `show()`, `is_correct()`, `correct_choice()`, `to_dict()`, `from_dict()`.
- `QuizGame`: the whole game.
  - Attributes: `quizzes`, `best_score`, `data_file`.
  - Methods: `run()`, `show_menu()`, `play_quiz()`, `add_quiz()`, `show_quiz_list()`, `show_score()`, `read_number()`, `read_text()`, `load()`, `save()`.

## Data File (`state.json`)

- **Path:** `state.json` in the project root folder (the same folder as `main.py`). The program always finds it there, even when started from another folder.
- **Role:** keeps the quiz list and the best score after the program closes. It is created on the first save, and it is saved when you add a quiz, get a new best score, exit, or press Ctrl+C.
- **Encoding:** UTF-8.
- **Structure:**

```json
{
  "quizzes": [
    {
      "question": "How many players does each football team have on the field?",
      "choices": ["9", "10", "11", "12"],
      "answer": 3
    }
  ],
  "best_score": 86
}
```

| Key | Type | Meaning |
|---|---|---|
| `quizzes` | list | All quizzes. |
| `quizzes[].question` | string | The question text. |
| `quizzes[].choices` | list of 4 strings | The 4 choices, in order. |
| `quizzes[].answer` | number (1 to 4) | The number of the correct choice. |
| `best_score` | number (0 to 100) or `null` | The best score in percent. `null` means no game has been played yet. |

To reset the game, delete `state.json`. The default quizzes will be used on the next run.
