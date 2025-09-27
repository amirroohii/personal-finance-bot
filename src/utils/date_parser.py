# src/utils/date_parser.py

from datetime import date
import jdatetime
import re

def parse_date_input(text_input: str) -> date | None:
    """
    Parses a user's date input.
    Accepts 'امروز' or a Jalali date in 'YYYY/MM/DD' format.
    Returns a standard Python `date` object on success, otherwise None.
    """
    text_input = text_input.strip()

    # Case 1: User types 'امروز'
    if text_input == "امروز":
        return jdatetime.date.today().togregorian()

    # Case 2: User enters a date like 1403/07/06
    # We use regex to validate the format YYYY/MM/DD
    match = re.match(r'^(\d{4})[/-](\d{1,2})[/-](\d{1,2})$', text_input)
    if match:
        try:
            year, month, day = map(int, match.groups())
            # Convert Jalali date to Gregorian date (which is standard for databases)
            gregorian_date = jdatetime.date(year, month, day).togregorian()
            return gregorian_date
        except (ValueError, TypeError):
            # Handles invalid dates like 1403/13/40
            return None
            
    return None