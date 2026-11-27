
import os
import hmac

from flask import Flask, jsonify, request
from ai_engine import organize_tasks

app = Flask(__name__)


@app.route("/tasks")
def home():
    return jsonify({"status": "Backend is running"})


@app.route("/organize", methods=["POST"])
def organize():

    token = os.getenv("BACKEND_TOKEN", "")

    if not token or not hmac.compare_digest(
        request.headers.get("Authorization", ""),
        f"Bearer {token}"
    ):
        return jsonify({"error": "Unauthorized"}), 401

    data = request.get_json(silent=True) or {}
    tasks = data.get("tasks", [])

    if not isinstance(tasks, list) or not all(
        isinstance(task, str) for task in tasks
    ):
        return jsonify({"error": "Invalid tasks"}), 400

    try:
        organized = organize_tasks(tasks)

        return jsonify({
            "tasks": organized,
            "model": "OpenRouter AI"
        })

    except Exception as error:
        print("AI Error:", error)

        return jsonify({
            "error": "AI processing failed"
        }), 502


if __name__ == "__main__":
    app.run(port=5000)
