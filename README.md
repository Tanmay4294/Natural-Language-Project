# Natural Language Workout Extractor

This project tracks an exercise routine using natural language processing.
The user can type a workout in normal English instead of following a fixed format.

Example:

```text
Today I did 50 pushups, ran 3 kilometers, and cycled for 20 minutes.
```

The program detects exercises, repetitions, distances, and durations. It also saves the workout history in a JSON file.

## How To Run

```powershell
python workout_extractor.py
```

If Python is not recognized correctly, use the full Python path:

```powershell
& C:\Users\Tanmay\AppData\Local\Programs\Python\Python314\python.exe workout_extractor.py
```

## Required Installation

```powershell
python -m pip install spacy
python -m spacy download en_core_web_sm
```

## File Structure

- `workout_extractor.py` starts the program and calls the other functions.
- `load_nlp_model.py` loads the spaCy NLP model.
- `get_user_input.py` takes workout text from the user.
- `extract_exercise_data.py` extracts exercise details from the text.
- `find_exercises_in_text.py` detects known exercise names.
- `normalize_exercise_name.py` converts words like `ran` into `running`.
- `number_utils.py` extracts numbers and written numbers.
- `measurement_utils.py` extracts distances and durations.
- `display_results.py` prints the exercise summary.
- `save_workout_history.py` saves workout data into `workout_history.json`.
- `constants.py` stores exercise names, units, and written number values.
