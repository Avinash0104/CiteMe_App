# General utility helper functions
# This module contains reusable utility functions used across the application

import re
from typing import List

def clean_text(text: str) -> str:
    """
    Clean and normalize input text
    Removes extra whitespace, normalizes quotes, etc.
    """
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    # Normalize quotes
    text = text.replace('"', '"').replace('"', '"')
    text = text.replace(''', "'").replace(''', "'")
    return text.strip()

def extract_urls(text: str) -> List[str]:
    """
    Extract URLs from text
    Returns a list of found URLs
    """
    url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
    return re.findall(url_pattern, text)

def truncate_text(text: str, max_length: int = 200) -> str:
    """
    Truncate text to a maximum length with ellipsis
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."


