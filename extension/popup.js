let tasks = [];
let completed = [];
let currentFilter = "all";

const taskList = document.getElementById("task-list");
const status = document.getElementById("status");
const refresh = document.getElementById("refresh");
const aiModel=document.getElementById('ai-model');


async function loadTasks(forceRefresh = false) {

    refresh.disabled = true;

    try {
        const saved = await chrome.storage.local.get([
            "cachedTasks",
            "cachedModel",
            "completed"
        ]);

        completed = saved.completed || [];

        // Use cached tasks when opening the extension
        if (!forceRefresh && Array.isArray(saved.cachedTasks)) {

            tasks = saved.cachedTasks;

            if (aiModel) {
                aiModel.textContent =
                    saved.cachedModel || "Unknown AI";
            }

            status.textContent = "";
            renderTasks();

            return;
        }

        // Request new tasks only when necessary
        status.textContent = "Organizing tasks...";

        const response = await fetch(
            "http://127.0.0.1:5000/tasks"
        );

        if (!response.ok) {
            throw new Error("Request failed");
        }

        const data = await response.json();

        tasks = data.tasks;

        const model = data.model || "Unknown AI";

        if (aiModel) {
            aiModel.textContent = model;
        }

        // Save organized tasks in Chrome storage
        await chrome.storage.local.set({
            cachedTasks: tasks,
            cachedModel: model
        });

        status.textContent = "";

        renderTasks();

    } catch (error) {

        status.textContent = "Unable to load tasks.";
        console.error(error);

    } finally {

        refresh.disabled = false;

    }
}



function renderTasks() {
    taskList.innerHTML = "";

    const occurrences = new Map();

    tasks.forEach(task => {
        const count = occurrences.get(task.task) || 0;
        occurrences.set(task.task, count + 1);

        const id = JSON.stringify([task.task, count]);
        const isCompleted = completed.includes(id);

        if (currentFilter === "pending" && isCompleted) {
            return;
        }

        if (currentFilter === "completed" && !isCompleted) {
            return;
        }

        const li = document.createElement("li");

        li.className = `task ${task.priority.toLowerCase()}`;

        if (isCompleted) {
            li.classList.add("completed");
        }

        const checkbox = document.createElement("input");

        checkbox.type = "checkbox";
        checkbox.checked = isCompleted;
        checkbox.setAttribute("aria-label", task.task);

        checkbox.addEventListener("change", async () => {

            if (checkbox.checked) {
                completed.push(id);
            } else {
                completed = completed.filter(item => item !== id);
            }

            await chrome.storage.local.set({ completed });

            renderTasks();
        });

        const details = document.createElement("div");
        details.className = "task-details";

        const name = document.createElement("div");
        name.className = "task-name";
        name.textContent = task.task;

        const deadline = document.createElement("div");
        deadline.className = "deadline";
        deadline.textContent = task.deadline;

        const priority = document.createElement("span");
        priority.className = "priority";
        priority.textContent = isCompleted ? "Done" : task.priority;

        details.append(name, deadline);
        li.append(checkbox, details, priority);
        taskList.appendChild(li);
    });

    updateProgress();
}


function updateProgress() {
    const occurrences = new Map();

    const count = tasks.filter(task => {
        const index = occurrences.get(task.task) || 0;
        occurrences.set(task.task, index + 1);

        return completed.includes(
            JSON.stringify([task.task, index])
        );
    }).length;

    const percentage = tasks.length
        ? (count / tasks.length) * 100
        : 0;

    document.getElementById("progress-text").textContent =
        `${count}/${tasks.length} completed`;

    document.getElementById("progress-bar").style.width =
        `${percentage}%`;
}


document.querySelectorAll(".filters button").forEach(button => {

    button.addEventListener("click", () => {

        document.querySelectorAll(".filters button").forEach(btn => {
            btn.classList.remove("active");
        });

        button.classList.add("active");

        currentFilter = button.dataset.filter;

        renderTasks();
    });
});


refresh.addEventListener("click", ()=>{
    loadTasks(true);
});

loadTasks(false);
