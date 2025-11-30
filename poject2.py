import tkinter as tk
from tkinter import messagebox

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List App")
        self.root.geometry("400x500")
        self.root.config(bg="#2b2b2b")

        self.tasks = []

        # Heading
        tk.Label(root, text="TO-DO LIST", font=("Arial", 20, "bold"),
                 bg="#2b2b2b", fg="white").pack(pady=10)

        # Frame for listbox
        frame = tk.Frame(root)
        frame.pack(pady=10)

        # Scrollbar
        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Listbox
        self.listbox = tk.Listbox(frame, width=30, height=12, font=("Arial", 14),
                                  yscrollcommand=scrollbar.set, selectbackground="#4CAF50")
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH)

        scrollbar.config(command=self.listbox.yview)

        # Entry for new task
        self.entry = tk.Entry(root, font=("Arial", 14), width=25)
        self.entry.pack(pady=10)

        # Buttons
        tk.Button(root, text="Add Task", width=15, font=("Arial", 12),
                  bg="#4CAF50", fg="white", command=self.add_task).pack(pady=5)

        tk.Button(root, text="Delete Task", width=15, font=("Arial", 12),
                  bg="#f44336", fg="white", command=self.delete_task).pack(pady=5)

        tk.Button(root, text="Save Tasks", width=15, font=("Arial", 12),
                  bg="#2196F3", fg="white", command=self.save_tasks).pack(pady=5)

        self.load_tasks()

    def add_task(self):
        task = self.entry.get()
        if task.strip() == "":
            messagebox.showwarning("Warning", "Please enter a task!")
        else:
            self.listbox.insert(tk.END, task)
            self.entry.delete(0, tk.END)

    def delete_task(self):
        try:
            index = self.listbox.curselection()[0]
            self.listbox.delete(index)
        except:
            messagebox.showwarning("Warning", "Please select a task to delete!")

    def save_tasks(self):
        tasks = self.listbox.get(0, tk.END)
        with open("tasks.txt", "w") as file:
            for task in tasks:
                file.write(task + "\n")
        messagebox.showinfo("Saved", "Tasks saved successfully!")

    def load_tasks(self):
        try:
            with open("tasks.txt", "r") as file:
                for line in file:
                    self.listbox.insert(tk.END, line.strip())
        except:
            pass


# Run App
root = tk.Tk()
app = TodoApp(root)
root.mainloop()
