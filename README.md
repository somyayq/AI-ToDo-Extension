# AI To-Do Extension

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)
![Chrome](https://img.shields.io/badge/Chrome-Extension-4285F4?logo=googlechrome&logoColor=white)
![Render](https://img.shields.io/badge/Hosted_on-Render-46E3B7)
![Version](https://img.shields.io/badge/version-1.0.0-blue)

An AI-powered Chrome extension that transforms plain-text tasks from Windows Notepad into an organized, prioritized to-do list using OpenRouter AI and a cloud-hosted Flask backend.

## Overview

Write tasks in a simple text file, one task per line. The extension uses a lightweight local Python connector to send those tasks to a backend hosted on Render. AI analyzes the tasks, assigns priorities, and identifies deadlines. Results are displayed in a dark-themed Chrome popup.

## Features

- AI-powered task prioritization: High, Medium, and Low.
- Automatic deadline detection from task descriptions.
- Windows Notepad integration through a local text file.
- Dark-themed interface with color-coded priorities.
- Task completion checkboxes and progress tracking.
- All, Pending, and Completed task filters.
- Persistent completion status using Chrome local storage.
- Cached task results for fast reopening and reduced API usage.
- Manual refresh to synchronize saved changes.
- Cloud-hosted Flask backend with bearer-token authentication.
- Automatic, silent local connector startup through Windows Task Scheduler.

## System Architecture

```mermaid
flowchart TD
    A[Chrome Extension] <-->|GET /tasks| B[Local Python Connector]
    C[Windows Notepad - tasks.txt] --> B
    B <-->|HTTPS POST /organize| D[Flask Backend on Render]
    D <-->|AI processing| E[OpenRouter API]
    A <--> F[Chrome Local Storage]
    G[Windows Task Scheduler] --> H[Silent Startup Script]
    H --> B
```

The local connector reads the task file. The cloud backend performs AI processing without needing direct access to the Windows filesystem. The extension caches organized tasks and stores completion status locally.

## Technology Stack

| Layer | Technology |
| --- | --- |
| Frontend | HTML, CSS, JavaScript |
| Browser extension | Chrome Manifest V3 |
| Backend | Python, Flask |
| AI integration | OpenRouter API |
| HTTP communication | Requests, REST, JSON |
| Cloud hosting | Render, Gunicorn |
| Local storage | Chrome Storage API, text file |
| Environment management | uv, python-dotenv |
| Automation | Windows Task Scheduler, Batch, VBScript |
| Version control | Git, GitHub |

## Project Structure

```text
AI-ToDo-Extension/
├── backend/
│   ├── main.py
│   ├── ai_engine.py
│   └── requirements.txt
├── extension/
│   ├── manifest.json
│   ├── popup.html
│   ├── popup.js
│   └── style.css
├── local_connector.py
├── start_connector.bat
├── start_silent.vbs
├── pyproject.toml
├── .gitignore
├── README.md
├── .env                 # Local only
├── tasks.txt            # Local only
└── connector.log        # Generated locally
```

## Installation and Setup

### Prerequisites

- Windows 10 or 11
- Python 3 and uv (or pip)
- Google Chrome
- Git
- OpenRouter account and API key
- Render account for cloud deployment

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd AI-ToDo-Extension
```

### 2. Install dependencies

```bash
uv sync
```

If the required packages are not already declared in `pyproject.toml`, install them with:

```bash
uv add flask requests python-dotenv
```

### 3. Deploy the backend on Render

Create a Web Service connected to your GitHub repository using the following settings:

| Setting | Value |
| --- | --- |
| Language | Python |
| Root directory | `backend` |
| Build command | `pip install -r requirements.txt` |
| Start command | `gunicorn --bind 0.0.0.0:$PORT main:app` |

Generate a strong authentication token:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Set these environment variables in the Render dashboard:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
BACKEND_TOKEN=your_generated_secret_token
```

After deployment, visit the service's root URL to check that the backend is running.

### 4. Configure the local connector

Create a `.env` file in the project root:

```env
BACKEND_URL=https://your-backend.onrender.com
BACKEND_TOKEN=your_generated_secret_token
```

Use the same authentication token configured on Render. The OpenRouter API key stays on the cloud backend.

Create a `tasks.txt` file in the project root and enter one task per line:

```text
Finish project documentation
Submit report tomorrow
Pay internet bill today
Practice JavaScript
```

Run the local connector:

```bash
uv run python local_connector.py
```

Test the connector at `http://127.0.0.1:5000/tasks`.

### 5. Install the Chrome extension

1. Open Chrome and navigate to `chrome://extensions/`.
2. Enable **Developer mode**.
3. Click **Load unpacked**.
4. Select the project's `extension` folder.
5. Pin the extension to the Chrome toolbar.
6. Open the extension and click **Refresh** to retrieve tasks.

## API Reference

### Local connector

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/tasks` | Read local tasks and retrieve AI-organized results |

Base URL: `http://127.0.0.1:5000`

### Cloud backend

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | Backend health check |
| POST | `/organize` | Analyze and organize tasks using AI |

The `/organize` endpoint requires the header `Authorization: Bearer <BACKEND_TOKEN>` and a JSON request body:

```json
{
  "tasks": ["Pay internet bill today", "Practice JavaScript"]
}
```

Example successful response:

```json
{
  "model": "OpenRouter AI",
  "tasks": [
    {
      "task": "Pay internet bill today",
      "priority": "High",
      "deadline": "Today"
    },
    {
      "task": "Practice JavaScript",
      "priority": "Low",
      "deadline": "Flexible"
    }
  ]
}
```

AI-generated priorities and deadlines may vary.

## Automatic Background Startup (Windows)

The connector can start silently when the user logs in, without opening PyCharm.

1. Update the absolute project paths in `start_connector.bat` and `start_silent.vbs` to match your computer.
2. Ensure the batch file runs the virtual environment's Python executable and redirects output to `connector.log`.
3. Open Windows Task Scheduler and create a task named `AI ToDo Connector`.
4. Set the trigger to **At log on** for your user account.
5. Set the action to **Start a program** with these values:

| Field | Value |
| --- | --- |
| Program/script | `C:\Windows\System32\wscript.exe` |
| Add arguments | `"C:\path\to\AI-ToDo-Extension\start_silent.vbs"` |
| Start in | `C:\path\to\AI-ToDo-Extension` |

6. Select **Run only when user is logged on**. Disable AC-power-only and idle-only conditions if applicable.
7. Disable the execution time limit and configure the task not to start a second instance.
8. Stop any manually running connector, run the scheduled task, and test the extension.

VBScript must be available on your Windows installation. If startup fails, inspect `connector.log` and the Task Scheduler last run result.

## Usage

1. Open `tasks.txt` in Notepad.
2. Add or update tasks and save the file.
3. Open the Chrome extension and click Refresh.
4. Review AI-generated priorities and deadlines.
5. Mark completed tasks using the checkboxes and switch filters as needed.

The extension fetches tasks when no cache exists and when Refresh is clicked. Reopening the popup uses cached results rather than making another AI request.

## Security and Privacy

- Keep API keys and authentication tokens out of source control.
- Store the OpenRouter key in Render environment variables.
- Keep the local connector bound to `127.0.0.1`.
- Use HTTPS for communication with the cloud backend.
- Task text is transmitted to Render and OpenRouter for processing; avoid entering confidential information.
- Exclude local secrets, personal tasks and logs using `.gitignore`:

```gitignore
.env
.venv/
__pycache__/
.idea/
tasks.txt
connector.log
```

## Current Limitations

- The local connector must be running to refresh tasks.
- Internet access is required for AI processing.
- Free cloud hosting may introduce cold-start delays.
- Completion status is stored in Chrome and is not written back to Notepad.
- Changes to the text file require manual refresh.
- AI-generated priorities and deadlines should be reviewed by the user.

## Future Improvements

- Add, edit, and delete tasks directly from the extension.
- Two-way synchronization with the local task file.
- Deadline reminders and browser notifications.
- Last synchronization timestamp.
- Improved error handling and offline support.
- Support for additional AI models and task sources.

## Project Status

Version 1.0.0 — Initial MVP with cloud backend integration, persistent caching, and silent local connector execution. Designed as a personal productivity tool and full-stack AI development project.
