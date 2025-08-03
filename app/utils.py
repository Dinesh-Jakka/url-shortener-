# TODO: Implement utility functions here
# Consider functions for:
# - Generating short codes
# - Validating URLs
# - Any other helper functions you need

import string
import random
import re

def is_valid_web_url(link):
    """
    Checking whether the input is a valid URL (starting http:// or https://)
    Returns True if valid, else False.
    """
    url_pattern = re.compile(r'^(http|https)://[^\s]+$')
    return url_pattern.match(link) is not None


def create_short_code(code_len=6):
    # To generate a random short code using letters and digits.
    characters = string.ascii_letters + string.digits
    short_code = ''.join(random.choices(characters, k=code_len))
    return short_code