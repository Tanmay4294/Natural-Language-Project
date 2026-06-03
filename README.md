# Natural Language Workout Extractor

This project tracks an exercise routine using the Nutrition API.
The user can type a workout in normal English instead of following a fixed format.

Example:

```text
Today I did 50 pushups, ran 3 kilometers, and cycled for 20 minutes.
```

The program sends the workout text to the Nutrition API so it can detect exercises and estimate calories. It also saves the workout history in a JSON file.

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
python -m pip install requests python-dotenv
```

Create a `.env` file with your Nutrition API credentials:

```text
NUTRITION_API_ID=your_api_id
NUTRITION_API_KEY=your_api_key
```

## File Structure

- `workout_extractor.py` starts the program and calls the other functions.
- `get_user_input.py` takes workout text from the user.
- `nutrition_api.py` sends workout text to the Nutrition API for exercise detection and calorie estimates.
- `display_results.py` prints the exercise summary.
- `save_workout_history.py` saves workout data into `workout_history.json`.
