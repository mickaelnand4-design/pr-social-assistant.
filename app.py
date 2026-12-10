
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head><title>PR SOCIAL ASSISTANT</title></head>
    <body style="font-family:Arial;text-align:center;padding:40px">
    <h1>PR SOCIAL ASSISTANT</h1>
    <h3>Assistant is running</h3>
    <p>Dashboard is ready.</p>
    <p>Version 1.0</p>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "assistant": "PR SOCIAL ASSISTANT"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
