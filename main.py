"""Sports Quiz Game - a quiz game that runs in the terminal."""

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


def show_menu():
    """Print the main menu."""
    print()
    print(LINE)
    print(" Sports Quiz Game")
    print(LINE)
    for number, item in enumerate(MENU_ITEMS, start=1):
        print(f" {number}. {item}")
    print(LINE)


def run():
    """Main loop: show the menu and run the chosen feature."""
    while True:
        show_menu()
        choice = read_number(" Choose: ", 1, len(MENU_ITEMS))

        if choice == 1:
            print(" [Play Quiz] Coming soon.")
        elif choice == 2:
            print(" [Add Quiz] Coming soon.")
        elif choice == 3:
            print(" [Quiz List] Coming soon.")
        elif choice == 4:
            print(" [Check Score] Coming soon.")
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
