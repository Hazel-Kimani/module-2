import tkinter as tk
#from PIL import Image, ImageTk


def login():
    username = username_entry.get()
    password = password_entry.get()

    if username == "admin" and password == "1234":
        message_label.config(text="Login successful!")

    else:
        message_label.config(text="Invalid username or password!")


login_window = tk.Tk()


login_window.title("Login System")
login_window.geometry("500x400")
default_bg_color = login_window.cget("background")
login_window.configure(bg="white")
    
#image_path = "profile.jpg"
#img = ImageTk.PhotoImage(Image.open(image_path))
#title_label = tk.Label(login_window, image=img, background="blue")
#title_label.image = img
#title_label.place(x=450, y=20)


title_label2 = tk.Label(login_window, text="LOGIN SYSTEM", font=("Arial", 20, "bold"), background="blue")
title_label3 = tk.Label(login_window, text="Welcome! Please log in to continue", font=("Arial", 20, "bold"), background="blue")
title_label2.place(x=450, y=20)
title_label3.place(x=450, y=60)
username_label = tk.Label(login_window, text="Enter your username: ", font=("Arial", 12, "bold"), background="white", foreground="black")
username_label.place(x=450, y=110,width=200)
username_entry = tk.Entry(login_window,highlightbackground="blue", highlightcolor="blue", highlightthickness=1)
username_entry.place(x=450, y=140, width=200)

password_label = tk.Label(login_window, text="Enter your password: ", font=("Arial", 12, "bold"), background="white", foreground="black")
password_label.place(x=450, y=180,width=200)

password_entry = tk.Entry(login_window, show= "*", insertbackground="black", background="white", foreground="black")
password_entry.place(x=450, y=210, width=200)

login_button = tk.Button(login_window, text="->]LOGIN", command=login, background="blue", foreground="white")
login_button.place(x=450, y=240, width=200)

clear_button = tk.Button(login_window, text="Clear", command=lambda: [username_entry.delete(0, tk.END), password_entry.delete(0, tk.END), message_label.config(text="")])
clear_button.place(x=450, y=300, width=60)

exit_button = tk.Button(login_window, text="Exit", command=login_window.destroy, background="red", foreground="white")
exit_button.place(x=570, y=300, width=60)

message_label = tk.Label(login_window, text="")
message_label.place(x=450, y=220)

login_window.mainloop()