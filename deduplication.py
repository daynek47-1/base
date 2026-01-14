import difflib as dl
import re

def c_nm(n):
    """
    Normalizes a bonus name by removing HTML tags and collapsing whitespace.
    """
    if not n:
        return ""
    # Remove HTML tags
    n = re.sub(r'<[^>]+>', '', n)
    # Normalize whitespace
    n = ' '.join(n.split())
    return n.lower()

def e_nb(s):
    """
    Extracts all numbers from a string.
    """
    return re.findall(r'\d+', s)

def e_rn(s):
    """
    Extracts potential roman numerals (I, II, III, IV, V, VI, VII, VIII, IX, X)
    that appear as separate words.
    """
    return re.findall(r'\b(i{1,3}|iv|v|vi{1,3}|ix|x)\b', s)

def c_sm(s1, s2):
    """
    Calculates the similarity ratio between two strings using difflib.
    """
    return dl.SequenceMatcher(None, c_nm(s1), c_nm(s2)).ratio()

def i_fm(s1, s2, th=0.80):
    """
    Returns True if the similarity between two strings is above the threshold
    AND they don't have conflicting numbers or roman numerals.
    """
    c1 = c_nm(s1)
    c2 = c_nm(s2)
    
    if not c1 and not c2:
        return True
    if not c1 or not c2:
        return False
        
    r = dl.SequenceMatcher(None, c1, c2).ratio()
    
    if r < th:
        return False
        
    # Check for conflicting numbers
    n1 = e_nb(c1)
    n2 = e_nb(c2)
    if n1 != n2:
        if n1 and n2:
            return False
            
    # Check for conflicting roman numerals
    r1 = e_rn(c1)
    r2 = e_rn(c2)
    if r1 != r2:
        if r1 and r2:
            return False
            
    return True