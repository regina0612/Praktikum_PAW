
import { DashboardApp } from "./DashboardApp.js";

/* =================================
   1. DOM ELEMENTS
================================= */

const currentDateElement = document.getElementById("currentDate");
const welcomeTitle = document.querySelector(".welcome-section h2");
const taskList = document.getElementById("taskList");
const emptyState = document.getElementById("emptyState");
const totalTasksElement = document.getElementById("totalTasks");
const completedTasksElement = document.getElementById("completedTasks");
const pendingTasksElement = document.getElementById("pendingTasks");
const taskForm = document.getElementById("taskForm");
const taskTitleInput = document.getElementById("taskTitle");
const taskSubjectInput = document.getElementById("taskSubject");
const taskDeadlineInput = document.getElementById("taskDeadline");
const taskPriorityInput = document.getElementById("taskPriority");
const quoteTextElement = document.getElementById("quoteText");
const quoteAuthorElement = document.getElementById("quoteAuthor");
const refreshQuoteButton = document.getElementById("refreshQuoteBtn");

/* =================================
   2. VARIABLE DECLARATION
================================= */

const appName = "CampusMate";
let currentUser = "Student";
let editingTaskId = null;
let currentFilter = "all";
// Daftar quotes motivasi
const quotes = [
    {
        text: "Success is the sum of small efforts repeated day in and day out.",
        author: "Robert Collier"
    },
    {
        text: "The secret of getting ahead is getting started.",
        author: "Mark Twain"
    },
    {
        text: "Believe you can and you're halfway there.",
        author: "Theodore Roosevelt"
    },
    {
        text: "It always seems impossible until it's done.",
        author: "Nelson Mandela"
    },
    {
        text: "Great things are done by a series of small things brought together.",
        author: "Vincent van Gogh"
    }
];


/* =================================
   3. ARROW FUNCTIONS
================================= */

// Mendapatkan sapaan berdasarkan waktu
const getGreeting = () => {

    const hour = new Date().getHours();

    if (hour < 12) {
        return "Good Morning";
    } else if (hour < 18) {
        return "Good Afternoon";
    } else {
        return "Good Evening";
    }

};


// Mendapatkan tanggal saat ini
const getCurrentDate = () => {

    return new Date().toLocaleDateString("en-US", {
        weekday: "long",
        day: "numeric",
        month: "long",
        year: "numeric"
    });

};

// Menampilkan quote secara acak
const displayQuote = () => {

    // Mengambil indeks quote secara acak
    const randomIndex = Math.floor(
        Math.random() * quotes.length
    );

    // Mengambil quote berdasarkan indeks
    const selectedQuote = quotes[randomIndex];

    // Menampilkan quote dan author ke halaman
    quoteTextElement.textContent = `"${selectedQuote.text}"`;

    quoteAuthorElement.textContent = `— ${selectedQuote.author}`;

};
// Event listener untuk mengganti quote
refreshQuoteButton.addEventListener("click", () => {

    displayQuote();

});
// Memperbarui tampilan dashboard
const updateDashboard = () => {

    currentDateElement.textContent = getCurrentDate();

    welcomeTitle.textContent =
        `${getGreeting()}, ${currentUser}! ✨`;

};


/* =================================
   4. CREATE DASHBOARD OBJECT
================================= */

const dashboardApp = new DashboardApp();

/* =================================
   6. RENDER TASKS
================================= */

// Mengamankan teks agar tidak dianggap sebagai HTML
const escapeHTML = (value) => {

    return String(value).replace(/[&<>"']/g, character => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#039;"
    })[character]);

};


// Menampilkan daftar tugas
const renderTasks = () => {

    const tasks = dashboardApp.getTasks(currentFilter);

    if (tasks.length === 0) {

        taskList.innerHTML = "";
        emptyState.style.display = "block";

        return;

    }

    emptyState.style.display = "none";

    taskList.innerHTML = tasks.map(task => {

        const {
            id,
            title,
            subject,
            deadline,
            priority,
            completed
        } = task;

        return `
            <article class="task-item ${completed ? "completed" : ""}">

                <div class="task-info">

                    <h4>${escapeHTML(title)}</h4>

                    <p>${escapeHTML(subject)}</p>

                    <p>Deadline: ${escapeHTML(deadline)}</p>

                    <span class="priority">
                        ${escapeHTML(priority)}
                    </span>

                </div>

                <div class="task-actions">

                    <button data-action="toggle" data-id="${id}">
                        ${completed ? "Undo" : "Complete"}
                    </button>

                    <button data-action="edit" data-id="${id}">
                        Edit
                    </button>

                    <button data-action="delete" data-id="${id}">
                        Delete
                    </button>

                </div>

            </article>
        `;

    }).join("");

};


// Memperbarui statistik dan daftar tugas
const renderDashboard = () => {

    const {
        total,
        completed,
        pending
    } = dashboardApp.getTaskSummary();

    totalTasksElement.textContent = total;
    completedTasksElement.textContent = completed;
    pendingTasksElement.textContent = pending;

    renderTasks();

};


/* =================================
   CREATE & UPDATE TASK
================================= */

const handleTaskSubmit = (event) => {

    event.preventDefault();

    const taskData = {
        title: taskTitleInput.value.trim(),
        subject: taskSubjectInput.value.trim(),
        deadline: taskDeadlineInput.value,
        priority: taskPriorityInput.value
    };

    if (
        !taskData.title ||
        !taskData.subject ||
        !taskData.deadline ||
        !taskData.priority
    ) {
        alert("Please complete all fields!");
        return;
    }

    // Jika sedang mengedit tugas
    if (editingTaskId !== null) {

        dashboardApp.updateTask(
            editingTaskId,
            taskData
        );

        console.log("Task successfully updated!");

        editingTaskId = null;

    } else {

        // Jika menambahkan tugas baru
        dashboardApp.addTask(taskData);

        console.log("Task successfully added!");

    }

    // Mengembalikan tombol form
    const submitButton = taskForm.querySelector(
        'button[type="submit"]'
    );

    submitButton.textContent = "Add Task";

    taskForm.reset();

    renderDashboard();

};


// Menghubungkan form dengan fungsi
taskForm.addEventListener("submit", handleTaskSubmit);


/* =================================
   TASK ACTIONS
================================= */

// Mengelola tombol pada setiap task
taskList.addEventListener("click", (event) => {

    const button = event.target.closest("button[data-action]");

    if (!button) return;

    const taskId = Number(button.dataset.id);
    const action = button.dataset.action;

    // Mencari tugas berdasarkan ID
    const selectedTask = dashboardApp.tasks.find(
        task => task.id === taskId
    );

    if (!selectedTask) return;


    // COMPLETE TASK
    if (action === "toggle") {

        dashboardApp.toggleTask(taskId);

        console.log("Task status updated!");

    }


    // DELETE TASK
    else if (action === "delete") {

        const confirmation = confirm(
            `Are you sure you want to delete "${selectedTask.title}"?`
        );

        if (confirmation) {

            dashboardApp.deleteTask(taskId);

            console.log("Task successfully deleted!");

        }

    }


    // EDIT TASK
    else if (action === "edit") {

        editingTaskId = taskId;

        // Mengisi form dengan data tugas
        taskTitleInput.value = selectedTask.title;
        taskSubjectInput.value = selectedTask.subject;
        taskDeadlineInput.value = selectedTask.deadline;
        taskPriorityInput.value = selectedTask.priority;

        // Mengubah teks tombol
        const submitButton = taskForm.querySelector(
            'button[type="submit"]'
        );

        submitButton.textContent = "Save Changes";

        // Mengarahkan pengguna ke form
        taskForm.scrollIntoView({
            behavior: "smooth",
            block: "center"
        });

        console.log("Editing task:", selectedTask);

    }

    renderDashboard();

});
/* =================================
   TASK FILTER
================================= */

// Mengambil semua tombol filter
const filterButtons = document.querySelectorAll(".filter-btn");

// Mengatur filter berdasarkan tombol yang dipilih
filterButtons.forEach(button => {

    button.addEventListener("click", () => {

        // Mengambil nilai filter
        currentFilter = button.dataset.filter;

        // Menghapus class active dari semua tombol
        filterButtons.forEach(btn => {
            btn.classList.remove("active");
        });

        // Memberikan class active pada tombol terpilih
        button.classList.add("active");

        // Memperbarui daftar tugas
        renderTasks();

    });

});
/* =================================
   7. INITIALIZE APPLICATION
================================= */

const initializeApp = () => {

    updateDashboard();
    displayQuote();
    renderDashboard();
    console.log(`${appName} berhasil dijalankan!`);
    console.log("Task Summary:", dashboardApp.getTaskSummary());

};


// Menjalankan aplikasi
initializeApp();
