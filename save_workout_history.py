"""
save_workout_history.py
-----------------------

This file contains the function that saves workout data into JSON.
"""

import json
from datetime import datetime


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
