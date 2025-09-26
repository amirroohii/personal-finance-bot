#src/utils/clean.py

def clean_input(text: str) -> str:
    """
    Sanitizes user input (e.g., full_name, username) for safe display in plain text messages.
    Removes invisible Unicode characters that break Telegram's message parsing,
    but DOES NOT escape HTML entities — because we want to display the name exactly as entered.
    
    Example:
        Input:  "امیر\u200Dحسین" → Output: "امیرحسین"
        Input:  "</amirhossein>" → Output: "</amirhossein>" (shown as-is)
        Input:  "<script>alert(1)</script>" → Output: "<script>alert(1)</script>" (safe in plain text)
    
    Why not escape? Because we use plain text mode — not HTML.
    Telegram will render <, >, & as literal characters. No XSS risk.
    """
    if not isinstance(text, str):
        return ""

    # List of dangerous invisible Unicode characters
    invisible_chars = [
        '\u200B',  # Zero Width Space
        '\u200C',  # Zero Width Non-Joiner
        '\u200D',  # Zero Width Joiner
        '\uFEFF',  # Byte Order Mark
        '\u2060',  # Word Joiner
        '\u2028',  # Line Separator
        '\u2029',  # Paragraph Separator
        '\u00A0',  # Non-breaking space (can cause layout issues)
    ]

    # Remove each invisible char
    for char in invisible_chars:
        text = text.replace(char, '')

    # Trim whitespace
    text = text.strip()

    return text