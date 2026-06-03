"""
Integration with 100 Days of Python Nutrition API for exercise calorie calculations.
"""
import os
import requests
from typing import Dict, List, Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


BASE_URL = "https://app.100daysofpython.dev"
EXERCISE_ENDPOINT = "/v1/nutrition/natural/exercise"
HEALTH_ENDPOINT = "/healthz"


def get_nutrition_headers() -> Optional[Dict[str, str]]:
    """
    Get authentication headers from environment variables.
    
    Returns:
        dict: Headers with x-app-id and x-app-key
        None: If credentials are missing
    """
    app_id = os.getenv('NUTRITION_API_ID')
    app_key = os.getenv('NUTRITION_API_KEY')
    
    if not app_id or not app_key:
        print("ERROR: API credentials not found!")
        print("Make sure environment variables are set: NUTRITION_API_ID and NUTRITION_API_KEY")
        return None
    
    return {
        'x-app-id': app_id,
        'x-app-key': app_key,
        'Content-Type': 'application/json'
    }


def check_api_health() -> bool:
    """
    Check if the Nutrition API is accessible.
    
    Returns:
        bool: True if API is healthy, False otherwise
    """
    try:
        response = requests.get(f"{BASE_URL}{HEALTH_ENDPOINT}", timeout=5)
        if response.status_code == 200:
            print("✓ Nutrition API is healthy")
            return True
        else:
            print(f"✗ API health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Could not connect to Nutrition API: {str(e)}")
        return False


def calculate_exercise_calories(
    exercise_description: str,
    weight_kg: Optional[int] = None,
    height_cm: Optional[int] = None,
    age: Optional[int] = None,
    gender: Optional[str] = None
) -> Optional[List[Dict]]:
    """
    Calculate calories burned for an exercise using the Nutrition API.
    
    Args:
        exercise_description (str): Natural language description of exercise (max 50 chars)
        weight_kg (int, optional): Weight in kg (1-500)
        height_cm (int, optional): Height in cm (1-300)
        age (int, optional): Age in years (1-150)
        gender (str, optional): "male" or "female"
    
    Returns:
        list: List of exercise data dicts with calories and details
        None: If request failed
    """
    headers = get_nutrition_headers()
    if not headers:
        return None
    
    # Build request body
    payload = {
        "query": exercise_description
    }
    
    # Add optional fields if provided
    if weight_kg is not None:
        payload["weight_kg"] = weight_kg
    if height_cm is not None:
        payload["height_cm"] = height_cm
    if age is not None:
        payload["age"] = age
    if gender is not None:
        payload["gender"] = gender
    
    try:
        response = requests.post(
            f"{BASE_URL}{EXERCISE_ENDPOINT}",
            json=payload,
            headers=headers,
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            if "exercises" in data:
                return data["exercises"]
            return data
        elif response.status_code == 401:
            print("ERROR: Invalid API credentials")
            return None
        elif response.status_code == 422:
            print("ERROR: Invalid request - check your parameters")
            return None
        elif response.status_code == 429:
            print("ERROR: Rate limit exceeded (60 requests/minute)")
            return None
        else:
            print(f"ERROR: API returned status {response.status_code}")
            return None
            
    except requests.exceptions.Timeout:
        print("ERROR: API request timed out")
        return None
    except requests.exceptions.ConnectionError:
        print("ERROR: Could not connect to Nutrition API")
        return None
    except Exception as e:
        print(f"ERROR: {str(e)}")
        return None


def format_exercise_results(exercises: List[Dict]) -> str:
    """
    Format exercise results for display.
    
    Args:
        exercises (list): List of exercise data from API
    
    Returns:
        str: Formatted string with exercise details
    """
    if not exercises:
        return "No exercises found"
    
    result = ""
    for i, exercise in enumerate(exercises, 1):
        result += f"\n{i}. {exercise.get('name', 'Unknown')}\n"
        result += f"   Input: {exercise.get('user_input', 'N/A')}\n"
        result += f"   Duration: {exercise.get('duration_min', 'N/A')} minutes\n"
        result += f"   Calories Burned: {exercise.get('nf_calories', 'N/A')} kcal\n"
        result += f"   MET: {exercise.get('met', 'N/A')}\n"
        if exercise.get('description'):
            result += f"   Description: {exercise.get('description')}\n"
    
    return result


if __name__ == "__main__":
    # Test the API
    print("Testing Nutrition API...\n")
    
    if check_api_health():
        print("\nTesting exercise calculation...")
        results = calculate_exercise_calories("swim for 1 hour")
        
        if results:
            print(format_exercise_results(results))
        else:
            print("Failed to get exercise data")
    else:
        print("API is not accessible")
