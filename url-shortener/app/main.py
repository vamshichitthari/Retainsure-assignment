from flask import Flask, jsonify, request, redirect

app = Flask(__name__)

# In-memory dictionary to store shortened URLs
url_store = {}

@app.route('/')
def health_check():
    return jsonify({'message': 'Healthy'}), 200

@app.route('/api/health')
def api_health():
    return jsonify({'status': 'ok'}), 200

@app.route('/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()
    if not data or 'url' not in data:
        return jsonify({'error': 'URL is required'}), 400
    original_url = data['url']
    short_code = str(len(url_store) + 1)
    url_store[short_code] = original_url
    short_url = request.host_url.rstrip('/') + '/' + short_code
    return jsonify({'short_url': short_url}), 200

@app.route('/<short_code>')
def redirect_short_url(short_code):
    if short_code not in url_store:
        return jsonify({'error': 'Short code not found'}), 404
    return redirect(url_store[short_code])
