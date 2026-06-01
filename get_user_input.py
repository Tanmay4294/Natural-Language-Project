"""
get_user_input.py
-----------------

This file contains the function that asks the user for workout text.
"""


def get_user_input():
    """
    Ask the user to enter their workout in normal English.
    The strip() method removes extra spaces from the start and end.
    """
    print("Enter today's workout:")
    workout_text = input("> ")
    workout_text = workout_text.strip()
    return workout_text
