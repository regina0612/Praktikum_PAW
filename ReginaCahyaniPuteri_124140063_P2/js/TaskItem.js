
export class TaskItem {

    constructor({
        id = Date.now(),
        title,
        subject,
        deadline,
        priority = "Medium",
        completed = false
    }) {

        this.id = id;
        this.title = title;
        this.subject = subject;
        this.deadline = deadline;
        this.priority = priority;
        this.completed = completed;

    }


    // Method untuk mengubah status tugas
    toggleComplete() {
        this.completed = !this.completed;
    }


    // Method untuk mendapatkan informasi tugas
    getDetails() {
        return `${this.title} - ${this.subject}`;
    }

}
