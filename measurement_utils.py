"""
measurement_utils.py
--------------------

This file contains a helper function for finding distances and durations.
"""

import re

from constants import WRITTEN_NUMBER_MAP
from number_utils import convert_written_number_to_digit


def find_measurement_in_text(text, unit_list):
    """
    Find a quantity and unit inside a smaller piece of text.

    This is useful for examples like:
    ran 3 kilometers
    cycled for 20 minutes

    The function receives a list of units, such as distance units or time units.
    It then searches for a pattern like:
    number + unit
    """
    escaped_units = []

    for unit in unit_list:
        escaped_units.append(re.escape(unit))

    units_regex_text = "|".join(escaped_units)

    # The regex below looks for a number followed by a unit.
    # Examples it can find:
    # 3 kilometers
    # 20 minutes
    # 2.5 miles
    digit_pattern = r"\b(\d+(\.\d+)?)\s*(" + units_regex_text + r")\b"
    digit_match = re.search(digit_pattern, text, re.IGNORECASE)

    if digit_match is not None:
        quantity = digit_match.group(1)
        unit = digit_match.group(3)
        return quantity + " " + unit

    # This second regex handles simple written-number cases:
    # half an hour
    # thirty minutes
    written_number_words = "|".join(WRITTEN_NUMBER_MAP.keys())
    word_pattern = r"\b(" + written_number_words + r")\s*(an|a)?\s*(" + units_regex_text + r")\b"
    word_match = re.search(word_pattern, text, re.IGNORECASE)

    if word_match is not None:
        number_word = word_match.group(1)
        unit = word_match.group(3)
        number_value = convert_written_number_to_digit(number_word)
        return str(number_value) + " " + unit

    return None
