from flask import Flask, request, jsonify, redirect, abort
from app.utils import is_valid_web_url, create_short_code
from app.models import store_url, get_url, increment_clicks, get_stats

app = Flask(_name_)

@app.route('/')
def health_check():
    # Basic service health check endpoint.
    return jsonify({
        "status": "healthy",
        "service": "URL Shortener API"
    })

@app.route('/api/health')
def api_health():
    # API-specific health status check.
    return jsonify({
        "status": "ok",
        "message": "URL Shortener API is running"
    })

@app.route('/api/shorten', methods=['POST'])
def shorten_url():
    # Shortens a given URL and returns the short version.
    data = request.get_json()
    link = data.get("url")

    if not link or not is_valid_web_url(link):
        return jsonify({"error": "Invalid URL"}), 400

    code = create_short_code()
    store_url(code, link)

    return jsonify({
        "short_code": code,
        "short_url": f"http://localhost:5000/{code}"
    }), 201

@app.route('/<code>')
def redirect_to_url(code):
    # Redirects the user to the original URL using the short code.
    link_data = get_url(code)
    if link_data:
        increment_clicks(code)
        return redirect(link_data["url"])
    return abort(404)

@app.route('/api/stats/<code>')
def fetch_stats(code):
    # Provides usage info of a given short code.
    stats = get_stats(code)
    if stats is None:
        return jsonify({"error": "Short code not found"}), 404

    return jsonify(stats)

if _name_ == '_main_':
    app.run(host='0.0.0.0', port=5000, debug=True)