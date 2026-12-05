"""Sports Quiz Game - a quiz game that runs in the terminal.

Run with:  python main.py
"""

from quiz_game import QuizGame


def main():
    game = QuizGame()
    try:
        game.run()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C or end of input: do not crash. Save, then exit safely.
        print("\n Input stopped. Saving and exiting safely...")
        if game.save():
            print(" Saved. Goodbye!")


if __name__ == "__main__":
    main()
