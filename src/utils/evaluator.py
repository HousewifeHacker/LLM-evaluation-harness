# Evaluates pass or fail
from difflib import SequenceMatcher

def similarity(a, b):
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()

def evaluate_answer(expected, predicted):
    """Evaluate the predicted answer as pass/fail against the expected answer using a similarity score."""
    score = similarity(expected, predicted)

    if score > 0.8:
        return 1
    else:
        return 0