"""Default sports quizzes, used on the first run or when state.json is broken."""

from quiz import Quiz


def get_default_quizzes():
    """Return a new list of the default Quiz objects.

    A new list is made on every call, so changing the game's quiz list
    never changes the defaults.
    """
    return [
        Quiz(
            "How many players does each football team have on the field?",
            ["9", "10", "11", "12"],
            3,
        ),
        Quiz(
            "Which country won the 2022 FIFA World Cup in Qatar?",
            ["France", "Croatia", "Brazil", "Argentina"],
            4,
        ),
        Quiz(
            "In badminton, what do players hit instead of a ball?",
            ["Puck", "Shuttlecock", "Tee", "Disc"],
            2,
        ),
        Quiz(
            "In which sport did Indonesia win its first Olympic gold medal (1992)?",
            ["Badminton", "Weightlifting", "Archery", "Boxing"],
            1,
        ),
        Quiz(
            "How many points is a basketball shot from beyond the arc worth?",
            ["2", "3", "1", "4"],
            2,
        ),
        Quiz(
            "Which Grand Slam tennis tournament is played on grass?",
            ["US Open", "French Open", "Australian Open", "Wimbledon"],
            4,
        ),
        Quiz(
            "How long is a full marathon?",
            ["21.1 km", "42.195 km", "40 km", "50 km"],
            2,
        ),
    ]
