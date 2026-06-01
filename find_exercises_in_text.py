"""
find_exercises_in_text.py
-------------------------

This file contains the function that searches for known exercise words.
"""

import re

from constants import EXERCISE_NAME_MAP
from normalize_exercise_name import normalize_exercise_name


def find_exercises_in_text(workout_text):
    """
    Search for known exercise names in the user's text.

    This project uses a predefined exercise list because it is easier
    for beginners to understand than training a machine learning model.
    """
    found_exercises = []

    # Sort by length so "jumping jacks" is checked before shorter words.
    exercise_names = list(EXERCISE_NAME_MAP.keys())
    exercise_names.sort(key=len, reverse=True)

    for exercise_name in exercise_names:
        escaped_exercise_name = re.escape(exercise_name)
        exercise_pattern = r"\b" + escaped_exercise_name + r"\b"

        for match in re.finditer(exercise_pattern, workout_text, re.IGNORECASE):
            found_exercise = {
                "original_name": match.group(),
                "normalized_name": normalize_exercise_name(match.group()),
                "start_position": match.start(),
                "end_position": match.end(),
            }
            found_exercises.append(found_exercise)

    found_exercises.sort(key=lambda exercise: exercise["start_position"])
    return found_exercises
