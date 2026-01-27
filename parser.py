import re
import urllib.parse

def extract_variable(text, var_name):
    """
    Extracts a variable value from a string of HTML/JS.
    Handles 'var/const/let NAME = "VALUE"', 'NAME:"VALUE"', and unquoted numbers.
    """
    # 1. Try standard variable assignment: const NAME = "VALUE"
    # Handles both single and double quotes
    var_pattern = r'(?:var|const|let)\s+' + var_name + r'\s*=\s*["\']([^"\']+)["\']'
    match = re.search(var_pattern, text)
    if match: 
        return match.group(1)
    
    # 2. Try unquoted numeric assignment: const NAME = 123
    num_pattern = r'(?:var|const|let)\s+' + var_name + r'\s*=\s*(\d+)'
    match = re.search(num_pattern, text)
    if match:
        return match.group(1)
    
    # 3. Try object property style: merchantId:"123"
    obj_pattern = var_name + r'\s*[:=]\s*["\']([^"\']+)["\']'
    match = re.search(obj_pattern, text)
    if match:
        return match.group(1)

    raise ValueError(f"Variable '{var_name}' not found in source.")

def get_merchant_details(html_content, session=None, base_url=None):
    """
    Extracts Merchant ID and Name from HTML or associated JS bundles.
    """
    # 1. Try extracting directly from the main HTML
    try:
        merchant_id = extract_variable(html_content, 'MERCHANTID')
        merchant_name = extract_variable(html_content, 'MERCHANTNAME')
        return merchant_id, merchant_name
    except ValueError:
        pass
        
    # 2. If not found in HTML, scan referenced JavaScript bundles
    if session and base_url:
        scripts = re.findall(r'<script[^>]+src=["\"]([^"\"]+)["\"]', html_content)
        # Prioritize likely entry points or index bundles
        candidates = [s for s in scripts if 'entry-index' in s or 'index' in s or 'app' in s]
        
        for script_src in candidates:
            script_url = urllib.parse.urljoin(base_url, script_src)
            try:
                response = session.get(script_url, timeout=10)
                if response.status_code != 200: 
                    continue
                js_content = response.text
                
                # Try standard variable extraction
                try:
                    merchant_id = extract_variable(js_content, 'MERCHANTID')
                    merchant_name = extract_variable(js_content, 'MERCHANTNAME')
                    return merchant_id, merchant_name
                except ValueError:
                    pass

                # Try camelCase object properties (common in minified Vue/React bundles)
                # merchantId:"1001", merchantName:"Casino69"
                id_match = re.search(r'merchantId\s*:\s*["\"]([^"\"]+)["\"]', js_content)
                name_match = re.search(r'merchantName\s*:\s*["\"]([^"\"]+)["\"]', js_content)
                
                if id_match:
                    return id_match.group(1), (name_match.group(1) if name_match else "Unknown")
                    
            except Exception:
                continue
                    
    raise ValueError("Could not find merchant identification details in HTML or JS.")