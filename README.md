## Project Overview

This is a simple URL shortener built using Flask. It takes a long URL and generates a short code. When someone visits the short link, they get redirected to the original URL.

The project only uses in-memory storage (dictionaries), as required. No database or external libraries were used except Flask and Pytest.

## Key Features

- Shortens valid URLs with random codes
- Keeps track of how many times a short URL was used
- Shows when the short code was created
- Includes health check endpoints

## Design Decisions

- Routes are kept separate from business logic for better structure
- Used a utility file for reusable functions (like URL validation)
- Stored data in memory to keep it simple and fast

## Error Handling

- Invalid or missing URLs return a clear 400 response
- If a short code is not found, it returns 404
- Redirects only happen if the short code exists

## Testing

Used pytest to test:
- Health checks (/ and /api/health)
- Valid and invalid URL inputs
- Redirection logic
- Stats endpoint including click count and creation time
- Nonexistent code stats

## How to Run

Install dependencies:
```bash
pip install -r requirements.txt