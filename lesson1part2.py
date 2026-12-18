import tkinter as tk
def greet():
    name = name_entry.get()
    welcome_label.config(text=f"Welcome back, {name}!")

window = tk.Tk()
window.title("Student welcome app")
window.geometry("400x200")
name_label = tk.Label(window, text="Enter your name:")
name_label.pack()

name_entry = tk.Entry(window)
name_entry.pack()

button = tk.Button(window, text="Say Hello", command=greet)
button.pack()

welcome_label = tk.Label(window, text="")
welcome_label.pack()

window.mainloop()

