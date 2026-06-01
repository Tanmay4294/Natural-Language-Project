"""
extract_exercise_data.py
------------------------

This file contains the main extraction function.
"""

from constants import DISTANCE_UNITS, DURATION_UNITS
from find_exercises_in_text import find_exercises_in_text
from measurement_utils import find_measurement_in_text
from number_utils import find_number_in_text


def extract_exercise_data(workout_text, nlp_model):
    """
    Extract exercise information from the user's workout text.

    Main steps:
    1. Use spaCy to process and tokenize the text.
    2. Detect known exercise names using the predefined exercise list.
    3. Use regular expressions to find numbers and units.
    4. Store everything in a list of dictionaries.
    """
    extracted_workout_data = []

    # spaCy processes the text and creates a document object.
    # We do not need advanced spaCy features here, but using doc makes it
    # easy to show how NLP text processing begins.
    document = nlp_model(workout_text)

    # This loop demonstrates tokenization.
    # Each token is a word, number, punctuation mark, or similar text piece.
    # We are not printing tokens by default because the final output should
    # stay clean for the user.
    tokens = []
    for token in document:
        tokens.append(token.text)

    found_exercises = find_exercises_in_text(workout_text)

    for index, found_exercise in enumerate(found_exercises):
        exercise_result = {
            "exercise": found_exercise["normalized_name"]
        }

        start_position = found_exercise["start_position"]
        end_position = found_exercise["end_position"]

        # To avoid mixing up exercises, we only examine text near the
        # current exercise. For example, in "50 pushups and ran 3 km",
        # the "3 km" should belong to running, not pushups.
        if index + 1 < len(found_exercises):
            next_exercise_start = found_exercises[index + 1]["start_position"]
        else:
            next_exercise_start = len(workout_text)

        if index > 0:
            previous_exercise_end = found_exercises[index - 1]["end_position"]
        else:
            previous_exercise_end = 0

        text_after_current_exercise = workout_text[end_position:next_exercise_start]
        text_before_current_exercise = workout_text[previous_exercise_end:start_position]

        distance = find_measurement_in_text(text_after_current_exercise, DISTANCE_UNITS)
        duration = find_measurement_in_text(text_after_current_exercise, DURATION_UNITS)
        reps = find_number_in_text(text_before_current_exercise)

        if distance is not None:
            exercise_result["distance"] = distance
        elif duration is not None:
            exercise_result["duration"] = duration
        elif reps is not None:
            exercise_result["reps"] = reps
        else:
            exercise_result["details"] = "No quantity, distance, or duration found"

        extracted_workout_data.append(exercise_result)

    return extracted_workout_data
