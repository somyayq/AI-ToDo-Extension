# AI To-Do Extension

An AI-powered Chrome extension that organizes your Notepad tasks according to their priority and deadlines.

## Installation and Setup

### Step 1: Download the project

- Click the green **Code** button on GitHub.
- Select **Download ZIP**.
- Extract the ZIP file to your computer.

### Step 2: Install Python

Download and install Python from https://www.python.org/downloads/.

Make sure to check **Add Python to PATH** during installation.

### Step 3: Install dependencies

Open Command Prompt inside the extracted project folder and run:

```bash
pip install flask requests python-dotenv
```

### Step 4: Configure the backend

Create a `.env` file inside the project folder and add:

```env
BACKEND_URL=your_backend_url
BACKEND_TOKEN=your_backend_token
```

### Just add ` https://ai-todo-extension.onrender.com/ ` in BACKEND_URL and use ` python -c "import secrets; print(secrets.token_hex(32))" ` and enter that in BACKEND_TOKEN

Contact the project owner to obtain authorized backend access.

### Step 5: Create your task file

Create a `tasks.txt` file inside the project folder and write your daily tasks, one per line.

Example:

```text
Complete Python project
Submit assignment tomorrow
Buy groceries
Learn JavaScript
```

### Step 6: Start the application

Open Command Prompt inside the project folder and run:

```bash
python local_connector.py
```

Keep the application running in the background.

### Step 7: Install the Chrome extension

1. Open Google Chrome.
2. Go to `chrome://extensions/`.
3. Enable **Developer mode**.
4. Click **Load unpacked**.
5. Select the `extension` folder from the downloaded project.
6. Pin the extension to your Chrome toolbar.

## How to Use

1. Write your daily tasks in `tasks.txt` using Notepad.
2. Save the file.
3. Open the Chrome extension.
4. Click **Refresh**.
5. AI will automatically organize your tasks.
6. Mark tasks as completed when you finish them.

Your tasks and completion progress are automatically saved in Chrome.

**Note:** An internet connection and a running local connector are required to refresh tasks. Tasks are sent to the cloud for AI processing.

Enjoy smarter task management!
