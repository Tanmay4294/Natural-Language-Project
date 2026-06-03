"""
display_results.py
------------------

This file contains the function that prints the final workout summary.
"""


def display_results(extracted_workout_data):
    """
    Print the extracted workout information in a clean format.
    """
    print()
    print("Exercise Summary")
    print("----------------")

    if len(extracted_workout_data) == 0:
        print("No exercises were returned by the Nutrition API.")
        print("Check your API credentials, internet connection, or workout text.")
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

        if "calories" in exercise_data:
            print("Calories Burned:", exercise_data["calories"], "kcal")

        if "met" in exercise_data:
            print("MET:", exercise_data["met"])

        if "api_detected_from" in exercise_data:
            print("API Detected From:", exercise_data["api_detected_from"])

        if "details" in exercise_data:
            print("Details:", exercise_data["details"])

    print()
    print("Total exercises detected:", len(extracted_workout_data))
