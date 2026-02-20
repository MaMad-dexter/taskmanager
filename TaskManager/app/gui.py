import tkinter as tk
from app.services.task_service import TaskService
from app.repositories.task_repository import TaskRepository

service = TaskService(TaskRepository())

def add_task():
    title = entry_title.get()
    desc = entry_desc.get()
    service.create(title, desc)
    listbox.insert(tk.END, title)

root = tk.Tk()
root.title("Task Manager")

entry_title = tk.Entry(root)
entry_title.pack()

entry_desc = tk.Entry(root)
entry_desc.pack()

btn = tk.Button(root, text="Add Task", command=add_task)
btn.pack()

listbox = tk.Listbox(root)
listbox.pack()

root.mainloop()