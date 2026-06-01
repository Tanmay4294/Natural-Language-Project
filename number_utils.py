"""
number_utils.py
---------------

This file contains helper functions for finding numbers in text.
"""

import re

from constants import WRITTEN_NUMBER_MAP


def convert_written_number_to_digit(text_value):
    """
    Convert simple written numbers into digits.

    This helps with phrases like:
    "half an hour" -> 0.5 hour
    "thirty squats" -> 30 squats
    """
    lower_case_text = text_value.lower()

    if lower_case_text in WRITTEN_NUMBER_MAP:
        return WRITTEN_NUMBER_MAP[lower_case_text]

    return None


def find_number_in_text(text):
    """
    Find the last number inside a smaller piece of text.

    This is used for repetition exercises.

    Example:
    In the text "I did 50", the function returns 50.

    Regular expressions are used here because they are very good at
    finding number patterns in text.
    """
    number_matches = list(re.finditer(r"\b\d+(\.\d+)?\b", text))

    if len(number_matches) > 0:
        last_number_match = number_matches[-1]
        number_text = last_number_match.group()

        if "." in number_text:
            return float(number_text)

        return int(number_text)

    # If no digit is found, check for simple written numbers.
    word_matches = list(re.finditer(r"\b[a-zA-Z]+\b", text))

    if len(word_matches) > 0:
        last_word_match = word_matches[-1]
        possible_number_word = last_word_match.group()
        return convert_written_number_to_digit(possible_number_word)

    return None
