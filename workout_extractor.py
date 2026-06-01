"""
Natural Language Workout Extractor
----------------------------------

Installation instructions:

1. Install spaCy:
   pip install spacy

2. Download the small English language model:
   python -m spacy download en_core_web_sm

Project goal:
This program lets a user type a workout in normal human language.
It then tries to extract exercise names, repetitions, distances, and durations.

Example input:
Today I did 50 pushups, ran 3 kilometers, and cycled for 20 minutes.
"""

import json
import re
from datetime import datetime

try:
    import spacy
except ImportError:
    spacy = None


# This dictionary is used to normalize exercise names.
# Normalization means converting different words for the same exercise
# into one common name.
#
# Example:
# "ran" and "jogging" both become "running".
EXERCISE_NAME_MAP = {
    "pushup": "pushups",
    "pushups": "pushups",
    "running": "running",
    "ran": "running",
    "jogging": "running",
    "cycling": "cycling",
    "cycled": "cycling",
    "walking": "walking",
    "walked": "walking",
    "squats": "squats",
    "jumping jacks": "jumping jacks",
    "plank": "plank",
    "swimming": "swimming",
}


# These words help us identify distance units in the user's sentence.
DISTANCE_UNITS = [
    "kilometer",
    "kilometers",
    "km",
    "meter",
    "meters",
    "m",
    "mile",
    "miles",
]


# These words help us identify duration or time units in the user's sentence.
DURATION_UNITS = [
    "second",
    "seconds",
    "minute",
    "minutes",
    "min",
    "mins",
    "hour",
    "hours",
    "hr",
    "hrs",
]


# Some common written phrases can mean numbers.
# This keeps the program beginner-friendly without needing advanced NLP logic.
WRITTEN_NUMBER_MAP = {
    "half": 0.5,
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "ten": 10,
    "twenty": 20,
    "thirty": 30,
    "forty": 40,
    "fifty": 50,
    "hundred": 100,
}


def load_nlp_model():
    """
    Load the spaCy English model.

    spaCy is an NLP library. NLP means Natural Language Processing.
    It helps Python understand text by breaking a sentence into tokens.

    Tokenization means splitting text into smaller pieces such as words,
    punctuation marks, and numbers.

    Example:
    "I ran 3 km." becomes tokens like:
    "I", "ran", "3", "km", "."
    """
    if spacy is None:
        print("The spaCy library is not installed.")
        print("Please run this command first:")
        print("pip install spacy")
        return None

    try:
        nlp_model = spacy.load("en_core_web_sm")
        return nlp_model
    except OSError:
        print("Could not load the spaCy model 'en_core_web_sm'.")
        print("Please run this command first:")
        print("python -m spacy download en_core_web_sm")
        return None


def get_user_input():
    """
    Ask the user to enter their workout in normal English.
    The strip() method removes extra spaces from the start and end.
    """
    print("Enter today's workout:")
    workout_text = input("> ")
    workout_text = workout_text.strip()
    return workout_text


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


def convert_written_number_to_digit(text_value):
    """
    Convert simple written numbers into digits.

    This helps with phrases like:
    "half an hour" -> 0.5 hour
    "thirty squats" -> 30 squats
    """
    lower_case_text = text_value.lower()

    if lower_case_text in WRITTEN_NUMBER_MAP:
        return WRITTEN_NUMBER_MAP[lower_case_text]

    return None


def find_number_before_position(workout_text, position):
    """
    Look for the closest number before an exercise name.

    This is useful for repetition exercises:
    "50 pushups" should become pushups -> 50 reps.

    Regular expressions are used here because they are very good at
    finding number patterns in text.
    """
    text_before_exercise = workout_text[:position]

    # This regex finds normal numbers such as 50, 3, or 2.5.
    number_matches = list(re.finditer(r"\b\d+(\.\d+)?\b", text_before_exercise))

    if len(number_matches) > 0:
        last_number_match = number_matches[-1]
        number_text = last_number_match.group()

        if "." in number_text:
            return float(number_text)

        return int(number_text)

    # If no digit is found, check for simple written numbers.
    word_matches = list(re.finditer(r"\b[a-zA-Z]+\b", text_before_exercise))

    if len(word_matches) > 0:
        last_word_match = word_matches[-1]
        possible_number_word = last_word_match.group()
        return convert_written_number_to_digit(possible_number_word)

    return None


def find_number_in_text(text):
    """
    Find the last number inside a smaller piece of text.

    This is used for repetition exercises.

    Example:
    In the text "I did 50", the function returns 50.
    """
    number_matches = list(re.finditer(r"\b\d+(\.\d+)?\b", text))

    if len(number_matches) > 0:
        last_number_match = number_matches[-1]
        number_text = last_number_match.group()

        if "." in number_text:
            return float(number_text)

        return int(number_text)

    word_matches = list(re.finditer(r"\b[a-zA-Z]+\b", text))

    if len(word_matches) > 0:
        last_word_match = word_matches[-1]
        possible_number_word = last_word_match.group()
        return convert_written_number_to_digit(possible_number_word)

    return None


def find_measurement_in_text(text, unit_list):
    """
    Find a quantity and unit inside a smaller piece of text.

    This is useful for examples like:
    ran 3 kilometers
    cycled for 20 minutes

    The function receives a list of units, such as distance units or time units.
    It then searches for a pattern like:
    number + unit
    """
    escaped_units = []

    for unit in unit_list:
        escaped_units.append(re.escape(unit))

    units_regex_text = "|".join(escaped_units)

    # The regex below looks for a number followed by a unit.
    # Examples it can find:
    # 3 kilometers
    # 20 minutes
    # 2.5 miles
    digit_pattern = r"\b(\d+(\.\d+)?)\s*(" + units_regex_text + r")\b"
    digit_match = re.search(digit_pattern, text, re.IGNORECASE)

    if digit_match is not None:
        quantity = digit_match.group(1)
        unit = digit_match.group(3)
        return quantity + " " + unit

    # This second regex handles simple written-number cases:
    # half an hour
    # thirty minutes
    written_number_words = "|".join(WRITTEN_NUMBER_MAP.keys())
    word_pattern = r"\b(" + written_number_words + r")\s*(an|a)?\s*(" + units_regex_text + r")\b"
    word_match = re.search(word_pattern, text, re.IGNORECASE)

    if word_match is not None:
        number_word = word_match.group(1)
        unit = word_match.group(3)
        number_value = convert_written_number_to_digit(number_word)
        return str(number_value) + " " + unit

    return None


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


def display_results(extracted_workout_data):
    """
    Print the extracted workout information in a clean format.
    """
    print()
    print("Exercise Summary")
    print("----------------")

    if len(extracted_workout_data) == 0:
        print("No known exercises were detected.")
        print("Try using words like pushups, running, cycling, walking, or squats.")
        return

    for exercise_data in extracted_workout_data:
        exercise_name = exercise_data["exercise"]
        display_name = exercise_name.title()

        print()
        print("Exercise:", display_name)

        if "reps" in exercise_data:
            print("Reps:", exercise_data["reps"])

        if "distance" in exercise_data:
            print("Distance:", exercise_data["distance"])

        if "duration" in exercise_data:
            print("Duration:", exercise_data["duration"])

        if "details" in exercise_data:
            print("Details:", exercise_data["details"])

    print()
    print("Total exercises detected:", len(extracted_workout_data))


def save_workout_history(extracted_workout_data, file_name="workout_history.json"):
    """
    Save the extracted workout data into a JSON file.

    JSON is a common format for storing structured data.
    It looks similar to Python dictionaries and lists.
    """
    history_entry = {
        "date_saved": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "workout": extracted_workout_data,
    }

    try:
        with open(file_name, "r", encoding="utf-8") as file:
            workout_history = json.load(file)
    except FileNotFoundError:
        workout_history = []
    except json.JSONDecodeError:
        workout_history = []

    workout_history.append(history_entry)

    with open(file_name, "w", encoding="utf-8") as file:
        json.dump(workout_history, file, indent=4)

    print("Workout data saved to", file_name)


def main():
    """
    The main function controls the whole program.
    Keeping this logic in one place makes the code easier to read.
    """
    nlp_model = load_nlp_model()

    if nlp_model is None:
        return

    workout_text = get_user_input()

    if workout_text == "":
        print("No workout text was entered. Please run the program again.")
        return

    extracted_workout_data = extract_exercise_data(workout_text, nlp_model)
    display_results(extracted_workout_data)

    if len(extracted_workout_data) > 0:
        save_workout_history(extracted_workout_data)


if __name__ == "__main__":
    main()
