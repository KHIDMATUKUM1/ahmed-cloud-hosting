from flask import Flask, jsonify
import os
app = Flask(__name__)

@app.get("/")
def home():
    return """<!doctype html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>Ahmed Cloud Hosting - Render</title><style>body{font:16px Arial;background:#0b1220;color:#eef4ff;margin:0;padding:8vh 8vw}main{max-width:760px;background:#111d30;border:1px solid #263b59;border-radius:20px;padding:32px}h1{font-size:42px}p{color:#aabbd3;line-height:1.6}.tag{color:#62d6c8;letter-spacing:2px}</style></head><body><main><p class='tag'>RENDER • DOCKER</p><h1>Ahmed Cloud Hosting</h1><p>Your Flask application is running inside a Docker container on Render.</p><p>Health check: <a href='/health'>/health</a></p></main></body></html>"""

@app.get("/health")
def health():
    return jsonify(status="ok", service="Ahmed Cloud Hosting", deployment="Docker")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
