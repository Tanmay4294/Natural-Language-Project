

from display_results import display_results
from extract_exercise_data import extract_exercise_data
from get_user_input import get_user_input
from load_nlp_model import load_nlp_model
from save_workout_history import save_workout_history


def main():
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
