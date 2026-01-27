import db as database
import csv
import json
import datetime
import requests
import sys
import ui as user_interface

def serialize_cookies(cookie_jar):
    """Convert CookieJar to list of dicts for JSON serialization."""
    if hasattr(cookie_jar, '__iter__'):
        return [{'name': cookie.name, 'value': cookie.value, 'domain': cookie.domain, 'path': cookie.path} for cookie in cookie_jar]
    return []

def deserialize_cookies(cookie_list):
    """Convert list of dicts back to a RequestsCookieJar."""
    cookie_jar = requests.cookies.RequestsCookieJar()
    if isinstance(cookie_list, list):
        for cookie_data in cookie_list:
            cookie_jar.set(
                cookie_data['name'], 
                cookie_data['value'], 
                domain=cookie_data.get('domain'), 
                path=cookie_data.get('path')
            )
    return cookie_jar

def load_session(username, url):
    """
    Loads session data from the database.
    Returns: {'cookie_jar': CookieJar, 'session_data': dict, 'timestamp': str} or None
    """
    results = database.Q("SELECT cookies, session_data, last_used_at FROM s WHERE username=? AND url=?", (username, url))
    if not results:
        return None
    
    raw_cookies, raw_session_data, timestamp = results[0]
    
    try:
        # SQLite might return bytes for BLOB columns; ensure we have strings for JSON parsing
        cookie_json = raw_cookies.decode('utf-8') if isinstance(raw_cookies, bytes) else raw_cookies
        session_json = raw_session_data.decode('utf-8') if isinstance(raw_session_data, bytes) else raw_session_data

        cookie_jar = deserialize_cookies(json.loads(cookie_json))
        session_data = json.loads(session_json)
        
        return {
            'cookie_jar': cookie_jar, 
            'session_data': session_data, 
            'timestamp': timestamp
        }
    except (json.JSONDecodeError, UnicodeDecodeError, KeyError):
        # Treat malformed or legacy (Pickle) data as invalid/expired
        return None

def save_session(username, url, cookie_jar, session_data):
    """Saves session data to the database using safe JSON serialization."""
    cookie_json = json.dumps(serialize_cookies(cookie_jar))
    session_json = json.dumps(session_data)
    
    database.Q(
        "REPLACE INTO s(username, url, cookies, session_data, last_used_at) VALUES(?, ?, ?, ?, CURRENT_TIMESTAMP)",
        (username, url, cookie_json, session_json)
    )

def initialize_csv(headers, file_path='data/bonuses.csv', overwrite=False):
    """Initializes a CSV file with the provided headers."""
    import os
    if not overwrite and os.path.exists(file_path):
        return
    with open(file_path, 'w', newline='', encoding='utf-8') as csv_file:
        csv.DictWriter(csv_file, headers).writeheader()

def append_to_csv(headers, row_data, file_path='data/bonuses.csv'):
    """Appends a single row of data to the specified CSV file."""
    with open(file_path, 'a', newline='', encoding='utf-8') as csv_file:
        csv.DictWriter(csv_file, headers).writerow(row_data)

def log_error(level, source, message):
    """Logs an error message to the system database and optionally to stderr."""
    if user_interface.VERBOSITY == "max":
        print(f"[{level}] {source}: {message}", file=sys.stderr)
    database.Q("INSERT INTO l(level, source, message) VALUES(?, ?, ?)", (level, source, message))

# --- Compatibility Aliases (to be updated in main.py) ---
L = load_session
S = save_session
ci = initialize_csv
ca = append_to_csv
err = log_error
