import tkinter as tk
from tkinter import messagebox


    
def add_task():

    task = entry.get()
    if task:
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Add Task", "Please enter a task before adding.")    


def delete_task():
    selected_task_index = listbox.curselection()
    if selected_task_index:
        listbox.delete(selected_task_index)
    else:
        messagebox.showwarning(
            "Delete Task", "Please select a task to delete.")

window = tk.Tk()
window.title("To-Do List")
window.geometry("600x400")
window.configure(bg="#F5E8D3")

Label = tk.Label(window, text="To-Do List", font=("Helvetica", 72), fg="#F5E8D3", bg="#58262E")
Label.pack(fill=tk.X)
listbox = tk.Listbox(window, font=("Helvetica", 16), fg="#F5E8D3", bg="#58262E")
listbox.pack(side=tk.TOP, pady=20, padx=20)
entry = tk.Entry(window, font=("Helvetica", 16), fg="#F5E8D3", bg="#58262E")
entry.pack(side=tk.TOP, pady=2, padx=20)
entry.bind("<Return>", lambda event: add_task())
butt1 = tk.Button(window, text="Add Task", font=("sans-serif", 16), fg="#F5E8D3", bg="#58262E",command=lambda: add_task())
butt1.pack(side=tk.TOP, pady=10, padx=20)
butt2 = tk.Button(window, text="Delete Task", font=("sans-serif", 16), fg="#F5E8D3", bg="#58262E",command=lambda: delete_task())
butt2.pack(side=tk.TOP, pady=10, padx=20)


label = tk.Label(window, text="Created by: @Anuj_Kumar_Gupta", font=("Helvetica", 12), fg="#F5E8D3", bg="#58262E")
label.pack(side=tk.BOTTOM, pady=10)

window.mainloop()