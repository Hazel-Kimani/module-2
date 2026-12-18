import tkinter as tk
window = tk.Tk()
window.title("This is my first GUI APP")
#window.geometry("200x700")
label = tk.Label(window, text="Hello World")
label2 = tk.Label(window, text="This is amaizing")
label.pack()
label2.pack()
window.mainloop()