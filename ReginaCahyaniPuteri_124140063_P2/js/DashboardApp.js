
import { TaskItem } from "./TaskItem.js";

export class DashboardApp {

constructor() {

    // Mengambil data tugas dari Local Storage
    const savedTasks = localStorage.getItem("campusMateTasks");

    try {

        this.tasks = savedTasks
            ? JSON.parse(savedTasks).map(
                task => new TaskItem(task)
            )
            : [];

    } catch (error) {

        console.error("Gagal mengambil data tugas:", error);

        this.tasks = [];

    }

}
// Menyimpan data tugas ke Local Storage
saveTasks() {

    localStorage.setItem(
        "campusMateTasks",
        JSON.stringify(this.tasks)
    );

}

    // CREATE: Menambahkan tugas
addTask(taskData) {

    const newTask = new TaskItem(taskData);

    this.tasks = [...this.tasks, newTask];

    // Menyimpan perubahan ke Local Storage
    this.saveTasks();

    return newTask;

}

    // READ: Mengambil seluruh tugas
    getTasks(filter = "all") {

        if (filter === "pending") {
            return this.tasks.filter(
                task => !task.completed
            );
        }

        if (filter === "completed") {
            return this.tasks.filter(
                task => task.completed
            );
        }

        return this.tasks;
    }
//updatetask
updateTask(id, updatedData) {

    this.tasks = this.tasks.map(task =>
        task.id === id
            ? new TaskItem({
                ...task,
                ...updatedData,
                id: task.id
            })
            : task
    );

    // Menyimpan perubahan ke Local Storage
    this.saveTasks();

}

    // UPDATE: Mengubah status tugas
toggleTask(id) {

    this.tasks = this.tasks.map(task =>
        task.id === id
            ? new TaskItem({
                ...task,
                completed: !task.completed
            })
            : task
    );

    // Menyimpan perubahan status ke Local Storage
    this.saveTasks();

}

    // DELETE: Menghapus tugas
    deleteTask(id) {

        this.tasks = this.tasks.filter(
            task => task.id !== id
        );

    }

    // Menghitung ringkasan tugas
    getTaskSummary() {

        const total = this.tasks.length;

        const completed = this.tasks.filter(
            task => task.completed
        ).length;

        const pending = total - completed;

        return {
            total,
            completed,
            pending
        };

    }

}
