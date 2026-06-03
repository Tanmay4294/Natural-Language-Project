"""
Load API configuration from environment variables.
"""
import os
from dotenv import load_dotenv


def load_nutrition_api_config():
    """
    Load nutrition API credentials from .env file.
    
    Returns:
        dict: Dictionary with 'api_id' and 'api_key' keys
        None: If credentials are not found
    """
    load_dotenv()
    
    api_id = os.getenv('NUTRITION_API_ID')
    api_key = os.getenv('NUTRITION_API_KEY')
    
    if not api_id or not api_key:
        print("ERROR: API credentials not found!")
        print("Make sure .env file is set up with NUTRITION_API_ID and NUTRITION_API_KEY")
        return None
    
    return {
        'api_id': api_id,
        'api_key': api_key
    }


if __name__ == "__main__":
    config = load_nutrition_api_config()
    if config:
        print("✓ API credentials loaded successfully")
    else:
        print("✗ Failed to load API credentials")
