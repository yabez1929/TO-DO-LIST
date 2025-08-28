import tkinter as tk
from tkinter import messagebox
import os
import json

# ----------------------------
# Storage Functions (JSON File)
# ----------------------------
FILE_NAME = "tasks.json"

def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f)

# ----------------------------
# Command Line Interface (CLI)
# ----------------------------
def cli_mode():
    tasks = load_tasks()

    def display_tasks():
        if not tasks:
            print("\n✅ No tasks in the list.")
        else:
            print("\n📋 Your To-Do List:")
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")

    while True:
        print("\n--- To-Do List Menu ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task")
        print("4. Save & Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            task = input("Enter task: ")
            tasks.append(task)
            print("✅ Task added!")

        elif choice == "2":
            display_tasks()

        elif choice == "3":
            display_tasks()
            if tasks:
                try:
                    task_num = int(input("Enter task number to remove: "))
                    if 1 <= task_num <= len(tasks):
                        removed = tasks.pop(task_num - 1)
                        print(f"❌ Removed task: {removed}")
                    else:
                        print("⚠️ Invalid task number!")
                except ValueError:
                    print("⚠️ Please enter a number.")

        elif choice == "4":
            save_tasks(tasks)
            print("💾 Tasks saved. Exiting CLI...")
            break
        else:
            print("⚠️ Invalid choice, try again.")

# ----------------------------
# Graphical User Interface (GUI)
# ----------------------------
def gui_mode():
    tasks = load_tasks()

    def refresh_listbox():
        listbox.delete(0, tk.END)
        for task in tasks:
            listbox.insert(tk.END, task)

    def add_task():
        task = entry.get()
        if task != "":
            tasks.append(task)
            save_tasks(tasks)
            refresh_listbox()
            entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "You must enter a task.")

    def delete_task():
        try:
            selected_task = listbox.curselection()[0]
            task = tasks.pop(selected_task)
            save_tasks(tasks)
            refresh_listbox()
            messagebox.showinfo("Deleted", f"❌ Task removed: {task}")
        except IndexError:
            messagebox.showwarning("Warning", "You must select a task to delete.")

    def clear_tasks():
        if messagebox.askyesno("Confirm", "Are you sure you want to clear all tasks?"):
            tasks.clear()
            save_tasks(tasks)
            refresh_listbox()

    # GUI Window
    root = tk.Tk()
    root.title("✅ To-Do List App")
    root.geometry("420x500")
    root.config(bg="#2c3e50")

    # Title
    tk.Label(root, text="📋 To-Do List", font=("Arial", 20, "bold"), fg="white", bg="#2c3e50").pack(pady=10)

    # Entry box
    entry = tk.Entry(root, width=30, font=("Arial", 14))
    entry.pack(pady=10)

    # Buttons Frame
    btn_frame = tk.Frame(root, bg="#2c3e50")
    btn_frame.pack(pady=10)

    add_btn = tk.Button(btn_frame, text="➕ Add Task", width=12, bg="#27ae60", fg="white", font=("Arial", 12), command=add_task)
    add_btn.grid(row=0, column=0, padx=5)

    delete_btn = tk.Button(btn_frame, text="❌ Delete Task", width=12, bg="#c0392b", fg="white", font=("Arial", 12), command=delete_task)
    delete_btn.grid(row=0, column=1, padx=5)

    clear_btn = tk.Button(btn_frame, text="🧹 Clear All", width=12, bg="#e67e22", fg="white", font=("Arial", 12), command=clear_tasks)
    clear_btn.grid(row=0, column=2, padx=5)

    # Task List
    listbox = tk.Listbox(root, width=40, height=15, font=("Arial", 12), selectbackground="#3498db")
    listbox.pack(pady=10)

    refresh_listbox()
    root.mainloop()

# ----------------------------
# Main Entry
# ----------------------------
if __name__ == "__main__":
    print("Choose Mode:")
    print("1. Command-Line Mode")
    print("2. GUI Mode")
    mode = input("Enter choice (1/2): ")

    if mode == "1":
        cli_mode()
    else:
        gui_mode()
