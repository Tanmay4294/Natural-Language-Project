

from display_results import display_results
from get_user_input import get_user_input
from nutrition_api import calculate_exercise_calories
from save_workout_history import save_workout_history


def convert_api_exercises_to_workout_data(api_exercises):
    """
    Convert Nutrition API exercise results into this project's workout format.
    """
    workout_data = []

    for api_exercise in api_exercises:
        exercise_data = {
            "exercise": api_exercise.get("name", "unknown exercise")
        }

        if api_exercise.get("duration_min") is not None:
            exercise_data["duration"] = {
                "value": api_exercise.get("duration_min"),
                "unit": "minutes"
            }

        if api_exercise.get("nf_calories") is not None:
            exercise_data["calories"] = api_exercise.get("nf_calories")

        if api_exercise.get("met") is not None:
            exercise_data["met"] = api_exercise.get("met")

        if api_exercise.get("user_input"):
            exercise_data["api_detected_from"] = api_exercise.get("user_input")

        workout_data.append(exercise_data)

    return workout_data


def main():
    workout_text = get_user_input()

    if workout_text == "":
        print("No workout text was entered. Please run the program again.")
        return

    api_exercises = calculate_exercise_calories(workout_text)

    if api_exercises:
        extracted_workout_data = convert_api_exercises_to_workout_data(api_exercises)
    else:
        extracted_workout_data = []

    display_results(extracted_workout_data)

    if len(extracted_workout_data) > 0:
        save_workout_history(extracted_workout_data)


if __name__ == "__main__":
    main()
