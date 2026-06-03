"""
Enhance exercise data with calorie information from the Nutrition API.
"""
from nutrition_api import calculate_exercise_calories, format_exercise_results


def enrich_exercises_with_calories(exercises_data, user_profile=None):
    """
    Take extracted exercise data and add calorie information from the Nutrition API.
    
    Args:
        exercises_data (list): List of exercise dicts from extract_exercise_data()
        user_profile (dict, optional): User info for more accurate calculations:
            {
                "weight_kg": int,
                "height_cm": int,
                "age": int,
                "gender": str ("male" or "female")
            }
    
    Returns:
        list: Enhanced exercise data with calorie information
    """
    enriched_exercises = []
    
    for exercise in exercises_data:
        enriched_exercise = exercise.copy()
        
        # Build query string from exercise and duration/distance
        query = exercise.get("exercise", "")
        
        if "duration" in exercise:
            query += f" for {exercise['duration']['value']} {exercise['duration']['unit']}"
        elif "distance" in exercise:
            query += f" {exercise['distance']['value']} {exercise['distance']['unit']}"
        elif "reps" in exercise:
            query += f" {exercise['reps']} reps"
        
        # Call Nutrition API
        api_params = {"exercise_description": query}
        
        if user_profile:
            if "weight_kg" in user_profile:
                api_params["weight_kg"] = user_profile["weight_kg"]
            if "height_cm" in user_profile:
                api_params["height_cm"] = user_profile["height_cm"]
            if "age" in user_profile:
                api_params["age"] = user_profile["age"]
            if "gender" in user_profile:
                api_params["gender"] = user_profile["gender"]
        
        # Get calorie data
        results = calculate_exercise_calories(**api_params)
        
        if results and len(results) > 0:
            best_match = results[0]  # Use the first (best) match
            enriched_exercise["calories"] = best_match.get("nf_calories")
            enriched_exercise["met"] = best_match.get("met")
            enriched_exercise["duration_minutes"] = best_match.get("duration_min")
            enriched_exercise["exercise_name"] = best_match.get("name")
        else:
            enriched_exercise["calories"] = "N/A"
            enriched_exercise["calories_error"] = "Could not calculate from API"
        
        enriched_exercises.append(enriched_exercise)
    
    return enriched_exercises


def display_enriched_exercises(enriched_data):
    """
    Display enriched exercise data in a nice format.
    
    Args:
        enriched_data (list): Enhanced exercise data with calories
    """
    print("\n" + "="*70)
    print("WORKOUT SUMMARY WITH CALORIE ESTIMATES")
    print("="*70 + "\n")
    
    total_calories = 0
    
    for i, exercise in enumerate(enriched_data, 1):
        print(f"{i}. {exercise.get('exercise', 'Unknown').upper()}")
        
        # Show what was extracted
        if "distance" in exercise:
            print(f"   Distance: {exercise['distance']['value']} {exercise['distance']['unit']}")
        elif "duration" in exercise:
            print(f"   Duration: {exercise['duration']['value']} {exercise['duration']['unit']}")
        elif "reps" in exercise:
            print(f"   Reps: {exercise['reps']}")
        
        # Show calorie data
        calories = exercise.get("calories", "N/A")
        if isinstance(calories, (int, float)):
            print(f"   Calories Burned: {calories} kcal")
            total_calories += calories
        else:
            print(f"   Calories: {exercise.get('calories_error', 'Could not calculate')}")
        
        if exercise.get("met"):
            print(f"   MET: {exercise.get('met')}")
        
        if exercise.get("exercise_name"):
            print(f"   Exercise Name (API): {exercise.get('exercise_name')}")
        
        print()
    
    print("="*70)
    if total_calories > 0:
        print(f"TOTAL CALORIES BURNED: {total_calories} kcal")
    print("="*70 + "\n")


if __name__ == "__main__":
    # Test example
    sample_exercises = [
        {
            "exercise": "swimming",
            "duration": {"value": 1, "unit": "hour"}
        },
        {
            "exercise": "running",
            "duration": {"value": 30, "unit": "minutes"}
        }
    ]
    
    user_profile = {
        "weight_kg": 70,
        "height_cm": 175,
        "age": 25,
        "gender": "male"
    }
    
    print("Enriching exercise data with calorie information...\n")
    enriched = enrich_exercises_with_calories(sample_exercises, user_profile)
    display_enriched_exercises(enriched)
