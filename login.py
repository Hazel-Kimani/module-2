import json
import tkinter as tk

from tkinter import messagebox

# from lesson2 import save_user, login_button


def load_users():
    try:
        with open("user.json", "r", encoding="utf-8") as file:
            users = json.load(file)
            return users if isinstance(users, dict) else {}
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_user(email, password, name):
    users = load_users()
    if email in users:
        return False
    users[email] = {"password": password, "name": name}
    with open("user.json", "w", encoding="utf-8") as file:
        json.dump(users, file, indent=4)
    return True


def check_login(email, password):
    users = load_users()
    user = users.get(email)
    return bool(user and user.get("password") == password)


def show_signup():
    messagebox.showinfo("Sign up", "Signup page coming soon")


def create_login_page(parent, signup_callback=None):

    PURPLE = "#A020F0"
    WHITE = "#FFFFFF"
    LIGHT_GREY = "#F8F8FC"
    
    main_frame = tk.Frame(parent)
    main_frame.pack(fill="both", expand=True)

    main_frame.grid_columnconfigure(0, weight=1)
    main_frame.grid_columnconfigure(1, weight=1)
    main_frame.grid_rowconfigure(0, weight=1)

    left_frame = tk.Frame(main_frame, bg=PURPLE)

    left_frame.grid(row=0, column=0, sticky="nsew")

    tk.Label(
        left_frame,
        text="PHOENIX ENTERPRISES",
        font=("Arial", 12, "bold"),
        fg=PURPLE,
        bg="black",
    ).pack(pady=(20, 10))
    tk.Label(
        left_frame,
        text="Welcome to the Login System",
        font=("Arial", 12, "bold"),
        fg=PURPLE,
        bg="black",
    ).pack(pady=(10, 20))

    right_frame = tk.Frame(main_frame, bg=WHITE)
    right_frame.grid(row=0, column=1, sticky="nsew")

    def clear_right():
        for widget in right_frame.winfo_children():
            widget.destroy()

    def make_entry(parent, placeholder):
        entry = tk.Entry(
            parent,
            font=("Arial", 12),
            fg="grey",
            bg=LIGHT_GREY,
            relief="flat",
            width=35,
        )
        entry.insert(0, placeholder)
        entry.pack(pady=8, padx=8)

        def on_click(_event):
            if entry.get() == placeholder:
                entry.delete(0, tk.END)
                entry.config(fg="black", show="*" if placeholder == "Password" else "")

        entry.bind("<FocusIn>", on_click)
        return entry

    def make_button(parent, text, command):
        button = tk.Button(
            parent,
            text=text,
            font=("Arial", 12, "bold"),
            fg=WHITE,
            bg=PURPLE,
            relief="flat",
            width=30,
            command=command,
            pady=8,
        )
        return button

    def show_login():
        clear_right()
        tk.Label(
            right_frame, text="WELCOME BACK", font=("Arial", 20, "bold"), bg=WHITE
        ).pack(pady=(50, 5))
        tk.Label(
            right_frame,
            text="Please login to your account",
            font=("Arial", 12),
            bg=WHITE,
            fg="grey",
        ).pack(pady=(0, 20))

        email = make_entry(right_frame, "Email Address")
        password = make_entry(right_frame, "Password")

        def login():
            if "@" not in email.get() or len(password.get()) < 8:
                messagebox.showerror("Error", "Enter valid email and password")
            else:
                messagebox.showinfo("Success", f"Welcome back, {email.get()}!")
                show_login()

        make_button(right_frame, "LOGIN", login).pack(pady=(15))
        tk.Label(right_frame, text="Don't have an account?", bg=WHITE).pack()
        tk.Button(
            right_frame,
            text="Create Account",
            font=("Arial", 12, "bold"),
            fg=PURPLE,
            bg=WHITE,
            relief="flat",
            command=show_signup,
        ).pack()

    # def show_register():
    #   clear_right()
    #  tk.Label(right_frame, text="CREATE ACCOUNT", font=("Arial", 20, "bold"), bg=WHITE).pack(pady=(40, 5))
    # tk.Label(right_frame, text="Create your account", font=("Arial", 12), bg=WHITE, fg="grey").pack(pady=(0, 15))

    # name = make_entry(right_frame, "Full Name")
    # email = make_entry(right_frame, "Email Address")
    # password = make_entry(right_frame, "Password")
    # confirm_password = make_entry(right_frame, "Confirm Password")

    # def register():
    #   if len(name.get()) < 3 or "@" not in email.get() or len(password.get()) < 8 or password.get() != confirm_password.get():
    #      messagebox.showerror("Error", "Enter valid details and ensure passwords match.")
    #   messagebox.showinfo("Success", f"Account created for {name.get()}!")
    #   show_login()

    # make_button(right_frame, "CREATE ACCOUNT", register).pack(pady=(15))
    # tk.Label(right_frame, text="Already have an account?", bg=WHITE).pack()
    # tk.Button(right_frame, text="LOGIN", font=("Arial", 12, "bold"), fg=PURPLE, bg=WHITE, relief="flat", command=show_login).pack()

    def save_user(email, password, name):
        try:
            with open("user.json", "r") as f:
                users = json.load(f)
        except:
            return False
        if email in users and users[email]["password"] == password:
            return True
        else:
            return False
        if check_login(email.get(), password.get()):
            print("Login successful!")
        else:
            print("Wrong email or password!")

    show_login()

    
    return main_frame