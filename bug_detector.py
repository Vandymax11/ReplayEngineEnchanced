import json
import re

def load_patterns(patterns_path='config/bug_patterns.json'):
    with open(patterns_path, 'r') as f:
        return json.load(f)

def detect_bugs(event):
    patterns = load_patterns()
    bugs = []
    payload = str(event.get('payload', ''))
    
    # Check SQL Injection
    for pattern in patterns['sql_injection']:
        if re.search(pattern, payload, re.IGNORECASE):
            bugs.append(f"SQL Injection detected: {pattern}")
    
    # Check XSS
    for pattern in patterns['xss']:
        if re.search(pattern, payload, re.IGNORECASE):
            bugs.append(f"XSS detected: {pattern}")
    
    # Add more checks (e.g., error patterns)
    return bugs