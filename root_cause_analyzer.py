def analyze_root_cause(event, bugs):
    # Simple heuristics
    causes = []
    if 'SQL' in ''.join(bugs):
        causes.append("Potential database query vulnerability")
    if 'XSS' in ''.join(bugs):
        causes.append("Input sanitization failure")
    # Add more heuristics
    return causes