
import os
import requests

from flask import Flask, jsonify
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")

app = Flask(__name__)

BACKEND_URL = os.getenv("BACKEND_URL", "").rstrip("/")
BACKEND_TOKEN = os.getenv("BACKEND_TOKEN")

task_file = Path(__file__).resolve().parent / "tasks.txt"


@app.route("/tasks")
def get_tasks():

    try:
        tasks = [
            line.strip()
            for line in task_file.read_text(
                encoding="utf-8"
            ).splitlines()
            if line.strip()
        ]

        if not tasks:
            return jsonify({
                "tasks": [],
                "model": "liquid/lfm-3-1.7b:free"
            })

        response = requests.post(
            f"{BACKEND_URL}/organize",
            headers={
                "Authorization": f"Bearer {BACKEND_TOKEN}",
                "Content-Type": "application/json"
            },
            json={
                "tasks": tasks
            },
            timeout=120
        )

        response.raise_for_status()

        return jsonify(response.json())

    except Exception as error:

        print("Connector Error:", error)

        return jsonify({
            "error": "Unable to organize tasks"
        }), 502


if __name__ == "__main__":

    if not BACKEND_URL or not BACKEND_TOKEN:
        raise ValueError("Missing backend configuration")

    app.run(host="127.0.0.1", port=5000)
