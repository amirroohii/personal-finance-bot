# src/utils/text_cleaner.py

def clean_input(text: str) -> str:
    """
    Removes invisible Unicode characters (like LTR/RTL marks) from a string.
    These characters can be problematic when saving to the database.
    """
    if not text:
        return ""
    
    # List of common invisible characters to remove
    # \u200e: LEFT-TO-RIGHT MARK
    # \u200f: RIGHT-TO-LEFT MARK
    # \u202a to \u202e: Embedding and override characters
    invisible_chars = [
        '\u200e', '\u200f', '\u202a', '\u202b', '\u202c', '\u202d', '\u202e'
    ]
    
    for char in invisible_chars:
        text = text.replace(char, '')
        
    return text.strip()