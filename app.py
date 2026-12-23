import os
from datetime import datetime, timezone
from flask import Flask, jsonify

app = Flask(__name__)

# In-memory notes store for Week 1
NOTES = [
    {"id": 1, "title": "Git Workflow", "content": "Use small, meaningful Conventional Commits."},
    {"id": 2, "title": "Docker Basics", "content": "Bind apps to 0.0.0.0 so containers accept external traffic."},
    {"id": 3, "title": "Production Hygiene", "content": "Run with gunicorn and a non-root user, never root."},
]


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "service": "DevDeploy Notes API",
        "message": "Welcome to the DevDeploy Notes API",
        "endpoints": ["/", "/notes", "/health"],
    }), 200


@app.route("/notes", methods=["GET"])
def get_notes():
    return jsonify({
        "count": len(NOTES),
        "notes": NOTES,
    }), 200


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port)