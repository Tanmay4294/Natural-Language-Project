"""
normalize_exercise_name.py
--------------------------

This file contains the function that converts exercise words into
one standard exercise name.
"""

from constants import EXERCISE_NAME_MAP


def normalize_exercise_name(exercise_name):
    """
    Convert exercise words into a standard exercise name.

    For example:
    ran      -> running
    jogging  -> running
    cycled   -> cycling
    walked   -> walking
    """
    lower_case_name = exercise_name.lower()

    if lower_case_name in EXERCISE_NAME_MAP:
        return EXERCISE_NAME_MAP[lower_case_name]

    return lower_case_name
