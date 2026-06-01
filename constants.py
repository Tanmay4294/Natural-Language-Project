"""
constants.py
------------

This file stores lists and dictionaries that are used by many parts
of the project.

Keeping these values in one file makes the program easier to update.
For example, if you want to add a new exercise, you can add it here.
"""


# This dictionary is used to normalize exercise names.
# Normalization means converting different words for the same exercise
# into one common name.
#
# Example:
# "ran" and "jogging" both become "running".
EXERCISE_NAME_MAP = {
    "pushup": "pushups",
    "pushups": "pushups",
    "running": "running",
    "ran": "running",
    "jogging": "running",
    "cycling": "cycling",
    "cycled": "cycling",
    "walking": "walking",
    "walked": "walking",
    "squats": "squats",
    "jumping jacks": "jumping jacks",
    "plank": "plank",
    "swimming": "swimming",
}


# These words help us identify distance units in the user's sentence.
DISTANCE_UNITS = [
    "kilometer",
    "kilometers",
    "km",
    "meter",
    "meters",
    "m",
    "mile",
    "miles",
]


# These words help us identify duration or time units in the user's sentence.
DURATION_UNITS = [
    "second",
    "seconds",
    "minute",
    "minutes",
    "min",
    "mins",
    "hour",
    "hours",
    "hr",
    "hrs",
]


# Some common written phrases can mean numbers.
# This keeps the program beginner-friendly without needing advanced NLP logic.
WRITTEN_NUMBER_MAP = {
    "half": 0.5,
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "ten": 10,
    "twenty": 20,
    "thirty": 30,
    "forty": 40,
    "fifty": 50,
    "hundred": 100,
}
