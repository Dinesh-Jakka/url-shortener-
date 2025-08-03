import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(_file_), '..')))
import pytest
from app.main import app

@pytest.fixture
def client():
    # Sets up the test client for Flask
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health_check(client):
    # Test the root health check endpoint
    res = client.get('/')
    assert res.status_code == 200
    body = res.get_json()
    assert body['status'] == 'healthy'
    assert body['service'] == 'URL Shortener API'

def test_api_health(client):
    # Test the /api/health endpoint for internal health
    res = client.get('/api/health')
    assert res.status_code == 200
    body = res.get_json()
    assert body['status'] == 'ok'

def test_invalid_url_submission(client):
    # Ensure that malformed URLs are rejected
    res = client.post('/api/shorten', json={"url": "invalid-url"})
    assert res.status_code == 400
    assert res.get_json()["error"] == "Invalid URL"

def test_empty_url_submission(client):
    # Ensure that empty URL input is rejected
    res = client.post('/api/shorten', json={"url": ""})
    assert res.status_code == 400

def test_successful_shortening(client):
    # Valid URL should return a short code and short URL
    res = client.post('/api/shorten', json={"url": "https://example.com"})
    assert res.status_code == 201
    data = res.get_json()
    assert "short_code" in data
    assert "short_url" in data

def test_redirect_and_stats(client):
    # Create short URL
    original_url = "https://openai.com"
    res = client.post('/api/shorten', json={"url": original_url})
    data = res.get_json()
    code = data["short_code"]

    # Check redirection works
    redir = client.get(f"/{code}", follow_redirects=False)
    assert redir.status_code == 302
    assert redir.headers["Location"] == original_url

    # Verify stats endpoint updates correctly
    stats = client.get(f"/api/stats/{code}")
    info = stats.get_json()
    assert info["url"] == original_url
    assert info["clicks"] >= 1
    assert "created_at" in info

def test_nonexistent_code_stats(client):
    # Requesting stats for an invalid short code returns 404
    res = client.get("/api/stats/invalid123")
    assert res.status_code == 404