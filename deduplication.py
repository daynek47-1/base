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

def extract_numbers(s):
    """
    Extracts all numbers from a string.
    """
    return re.findall(r'\d+', s)

def extract_roman_numerals(s):
    """
    Extracts potential roman numerals (I, II, III, IV, V, VI, VII, VIII, IX, X)
    that appear as separate words.
    """
    return re.findall(r'\b(i{1,3}|iv|v|vi{1,3}|ix|x)\b', s)

def calculate_similarity(s1, s2):
    """
    Calculates the similarity ratio between two strings using difflib.
    """
    return difflib.SequenceMatcher(None, clean_name(s1), clean_name(s2)).ratio()

def is_fuzzy_match(s1, s2, threshold=0.85):
    """
    Returns True if the similarity between two strings is above the threshold
    AND they don't have conflicting numbers or roman numerals.
    """
    c1 = clean_name(s1)
    c2 = clean_name(s2)
    
    if not c1 and not c2:
        return True
    if not c1 or not c2:
        return False
        
    ratio = difflib.SequenceMatcher(None, c1, c2).ratio()
    
    if ratio < threshold:
        return False
        
    # Check for conflicting numbers (e.g. "Bonus 1" vs "Bonus 2")
    n1 = extract_numbers(c1)
    n2 = extract_numbers(c2)
    if n1 != n2:
        if n1 and n2:
            return False
            
    # Check for conflicting roman numerals (e.g. "Level I" vs "Level II")
    r1 = extract_roman_numerals(c1)
    r2 = extract_roman_numerals(c2)
    if r1 != r2:
        if r1 and r2:
            return False
            
    return True
