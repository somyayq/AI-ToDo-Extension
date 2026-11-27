import json
import os
import requests

from pathlib import Path
from datetime import date
from dotenv import load_dotenv
from collections import Counter

load_dotenv(Path(__file__).resolve().parent.parent /".env")

API_KEY=os.getenv("OPENROUTER_API_KEY")

url="https://openrouter.ai/api/v1/chat/completions"


def organize_tasks(tasks):
    if not tasks:
        return []

    prompt = f"""
    Today is {date.today()}.

    Organize these tasks by urgency and importance.

    Assign each task:
    - priority: High, Medium or Low
    - deadline: detected deadline or Flexible

    Sort highest priority first.
    Keep the original task text unchanged.

    Return only a valid JSON array in this format:

    [
        {{
            "task": "Original task text",
            "priority": "High",
            "deadline": "Today"
        }}
    ]

    Do not include markdown or explanations.

    Tasks:
    {json.dumps(tasks)}
    """

    response = requests.post(
        url,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "liquid/lfm-3-1.7b:free",
            "messages": [
                {"role": "user", "content": prompt}
            ]
        },
        timeout=60
    )

    response.raise_for_status()


    content = response.json()["choices"][0]["message"]["content"]

    organized = json.loads(content)

    if not isinstance(organized, list):
        raise ValueError("Invalid AI response")

    for item in organized:
        if not isinstance(item, dict):
            raise ValueError("Invalid task")

        if item.get("priority") not in ["High", "Medium", "Low"]:
            raise ValueError("Invalid priority")

        if not isinstance(item.get("deadline"), str):
            raise ValueError("Invalid deadline")

        if not isinstance(item.get("task"), str):
            raise ValueError("Invalid task text")

    if Counter(item["task"] for item in organized) != Counter(tasks):
        raise ValueError("AI modified the tasks")

    return organized



if __name__=="__main__":
    task_file=Path(__file__).resolve().parent.parent / "tasks.txt"

    tasks=[
        line.strip()
        for line in task_file.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    print("Original tasks:")
    print(tasks)

    organized = organize_tasks(tasks)
    print("\nAI organized tasks:")
    print(json.dumps(organized,indent=4))

    print(organize_tasks(tasks))