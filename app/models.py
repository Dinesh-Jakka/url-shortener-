# TODO: Implement your data models here
# Consider what data structures you'll need for:
# - Storing URL mappings
# - Tracking click counts
# - Managing URL metadata

from datetime import datetime

url_db = {}

def store_url(code, url):
    """
    Save the mapping of short code to original URL in memory.
    Initialize the click count and created_at.
    """
    url_db[code] = {
        "url": url,
        "clicks": 0,
        "created_at": datetime.utcnow().isoformat()
    }

def get_url(code):
    # Fetch the original URL for a given short code.
    return url_db.get(code)

def increment_clicks(code):
    # Increase clicks
    if code in url_db:
        url_db[code]["clicks"] += 1

def get_stats(code):
    """
    Returns info of a given short code:
    - Original URL
    - Total click count
    - Created At
    """
    return url_db.get(code)