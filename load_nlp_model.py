"""
load_nlp_model.py
-----------------

This file contains the function that loads spaCy.
"""

try:
    import spacy
except ImportError:
    spacy = None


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
