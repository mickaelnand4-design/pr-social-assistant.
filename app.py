
import os
import requests
from flask import Flask, jsonify

app = Flask(__name__)

API_URL = "https://api.pr.social/api/v1"
API_KEY = os.getenv("PR_SOCIAL_API_KEY", "")

@app.route("/")
def home():
    return """
    <html>
    <head>
    <title>PR SOCIAL ASSISTANT</title>
    </head>
    <body style="font-family:Arial;text-align:center;padding:40px">
    <h1>PR SOCIAL ASSISTANT</h1>
    <h3>Assistant is running</h3>
    <p>API connection ready</p>
    <p>Version 2.0</p>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "assistant": "PR SOCIAL ASSISTANT"
    })

@app.route("/api-status")
def api_status():
    if not API_KEY:
        return jsonify({
            "status": "missing_api_key"
        }), 400

    try:
        response = requests.get(
            API_URL + "/services",
            headers={"X-API-Key": API_KEY},
            timeout=15
        )
        return jsonify({
            "status": "connected" if response.ok else "error",
            "http_code": response.status_code
        })
    except requests.RequestException:
        return jsonify({"status": "connection_error"}), 503

if __name__ == "__main__":
    app.run(host="0.0.0.0",
            port=int(os.environ.get("PORT", 10000)))
