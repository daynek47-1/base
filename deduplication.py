import difflib
import re

def clean_name(name):
    """
    Normalizes a bonus name by removing HTML tags and collapsing whitespace.
    """
    if not name:
        return ""
    # Remove HTML tags
    name = re.sub(r'<[^>]+>', '', name)
    # Normalize whitespace
    name = ' '.join(name.split())
    return name.lower()

def calculate_similarity(s1, s2):
    """
    Calculates the similarity ratio between two strings using difflib.
    """
    return difflib.SequenceMatcher(None, clean_name(s1), clean_name(s2)).ratio()

def is_fuzzy_match(s1, s2, threshold=0.85):
    """
    Returns True if the similarity between two strings is above the threshold.
    """
    return calculate_similarity(s1, s2) >= threshold
