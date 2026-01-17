import re

def count_valid_emails(emails):
    """
    Count the number of valid email addresses in the input list.
    
    Uses a basic email validation pattern to check for valid email format.
    
    Args:
        emails: List of strings to validate as email addresses.
    
    Returns:
        int: Number of valid email addresses found.
    """
    if not emails:
        return 0
    
    # Basic email regex pattern: local@domain format
    # Allows letters, numbers, dots, hyphens, underscores, and plus signs
    email_pattern = re.compile(r'^[a-zA-Z0-9._+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
    
    count = 0
    for email in emails:
        if email and isinstance(email, str) and email_pattern.match(email):
            count += 1
    
    return count
