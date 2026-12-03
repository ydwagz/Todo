from tkinter import Label, Button, Text, ttk
import tkinter as tk

root = tk.Tk()
root.geometry("600x600")
root.resizable(False, False)
root.title("ToDolist")

y_level = 130

style = ttk.Style()
style.theme_use("clam")

def show_input():
    global y_level
    text = entry.get()
    entry.delete(0, tk.END)

    new_label = tk.Label(root, text=f"- {text}",
                         font=("Arial", 20, "bold"),
                         padx=10, pady=5)
    new_label.place(x=140, y=y_level)
    y_level += 45

style.configure("Header.TLabel",
    font=("Arial", 24, "bold"),
    foreground="white",
    background="#2c3e50",
    padding=10
)

header_label = ttk.Label(root, text="TodoList", style="Header.TLabel")
header_label.place(x=220, y=50)

entry = tk.Entry(root, width=30, font=("Arial", 18),
                 bg="#313244", fg="white",
                 insertbackground="white",
                 relief="flat")
entry.place(x=110, y=480)

btn = tk.Button(root, text="+", command=show_input,
                font=("Arial", 16, "bold"),
                width=12, height=2,
                bg="#89b4fa", fg="#1e1e2e",
                activebackground="#74c7ec",
                relief="flat", padx=10, pady=5)
btn.place(x=210, y=530)

root.mainloop()   