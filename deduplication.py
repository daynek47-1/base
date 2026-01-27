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

def extract_numbers(text):
    """
    Extracts all sequences of digits from a string.
    """
    return re.findall(r'\d+', text)

def extract_roman_numerals(text):
    """
    Extracts potential roman numerals (I through X) that appear as separate words.
    """
    return re.findall(r'\b(i{1,3}|iv|v|vi{1,3}|ix|x)\b', text)

def calculate_similarity(string1, string2):
    """
    Calculates the similarity ratio between two strings using difflib.
    """
    return difflib.SequenceMatcher(None, clean_name(string1), clean_name(string2)).ratio()

def is_fuzzy_match(string1, string2, threshold=0.80):
    """
    Returns True if the similarity between two strings is above the threshold
    AND they don't have conflicting numbers or roman numerals (which often 
    distinguish different tiers of the same bonus).
    """
    cleaned1 = clean_name(string1)
    cleaned2 = clean_name(string2)
    
    if not cleaned1 and not cleaned2:
        return True
    if not cleaned1 or not cleaned2:
        return False
        
    ratio = difflib.SequenceMatcher(None, cleaned1, cleaned2).ratio()
    
    if ratio < threshold:
        return False
        
    # Check for conflicting numbers (e.g., "100% Bonus" vs "200% Bonus")
    nums1 = extract_numbers(cleaned1)
    nums2 = extract_numbers(cleaned2)
    if nums1 != nums2:
        if nums1 and nums2:
            return False
            
    # Check for conflicting roman numerals (e.g., "Bonus I" vs "Bonus II")
    romans1 = extract_roman_numerals(cleaned1)
    romans2 = extract_roman_numerals(cleaned2)
    if romans1 != romans2:
        if romans1 and romans2:
            return False
            
    return True

# Compatibility Aliases
c_nm = clean_name
e_nb = extract_numbers
e_rn = extract_roman_numerals
c_sm = calculate_similarity
i_fm = is_fuzzy_match
