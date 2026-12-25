import json
from tkinter import messagebox
import re
import customtkinter as ctk
from PIL import Image
from pathlib import Path


def create_signup_page(parent, show_login):

    BG = "#F8F8FC"
    PURPLE = "#A020F0"
    DARK = "#1C1C1C"
    TEXT = "#454260"
    BORDER = "#A6A6C5"


    # root = ctk.CTk()
    # root.geometry("1200x950")
    # root.title("Login System")
    # root.configure(fg_color=BG)


    IMAGE_DIR= Path(__file__).resolve().parent.parent.parent/"images"

    #load images
    left_image = ctk.CTkImage(
        light_image=Image.open(IMAGE_DIR/"logo.png"),
        size=(500,600)
    )

    user_icon = ctk.CTkImage(
        light_image=Image.open(IMAGE_DIR/"user-round.png"),
        size=(25,25)
    )

    mail_icon = ctk.CTkImage(
        light_image=Image.open(IMAGE_DIR/"mail.png"),
        size=(25,25)
    )

    lock_icon = ctk.CTkImage(
        light_image=Image.open(IMAGE_DIR/"lock-keyhole.png"),
        size=(25,25)
    )

    main_frame = ctk.CTkFrame(parent, fg_color = BG)
    main_frame.pack( fill="both", expand=True)
    main_frame.grid_columnconfigure(0, weight=5)
    main_frame.grid_columnconfigure(1, weight=1)
    main_frame.grid_rowconfigure(0, weight=10)

    left_frame = ctk.CTkFrame(main_frame, fg_color=PURPLE, corner_radius=0)
    left_frame.grid(row=0, column=0, sticky="nsew")

    image_label = ctk.CTkLabel(left_frame, image=left_image, text="")
    image_label.place(relx=0.5, rely=0.5, anchor="center")

    top_frame = ctk.CTkFrame(left_frame, fg_color="transparent")
    top_frame.place(x=5, y=55)
    institute_name = ctk.CTkLabel(top_frame, text="PHOENIX ENTERPRISES", font=("Arial", 20, "bold"), text_color="white")
    institute_name.pack(side="left")


    right_frame = ctk.CTkFrame(main_frame, fg_color=BG, corner_radius=0)
    right_frame.grid(row=0, column=1, sticky="nsew")


    heading = ctk.CTkLabel(
        right_frame,
        text="CREATE ACCOUNT",
        font=("Arial", 20, "bold"),
        text_color=DARK,
        justify="center"
    )
    heading.pack(pady=(30, 5))

    subtitle = ctk.CTkLabel(
        right_frame,
        text="Register to get started.",
        font=("Arial", 12),
        text_color=TEXT,
        justify="center"
    )
    subtitle.pack(pady=(0, 30))

    form = ctk.CTkFrame(right_frame, fg_color="transparent")
    form.pack()


    def create_entry(placeholder, icon, show=None):
        row = ctk.CTkFrame(form, fg_color="white", border_width=1, border_color=BORDER)
        row.pack(pady=8)

        ctk.CTkLabel(row, image=icon, text="", width=35).pack(
            side="left", padx=(12, 4), pady=8
        )
        entry = ctk.CTkEntry(
            row,
            placeholder_text=placeholder,
            width=280,
            height=40,
            border_width=0,
            fg_color="white",
            text_color=TEXT,
            show=show,
        )
        entry.pack(side="left", padx=(0, 12), pady=8)
        return entry


    name_entry = create_entry("Full Name", user_icon)
    email_entry = create_entry("Email Address", mail_icon)
    password_entry = create_entry("Password", lock_icon, show="*")
    confirm_password_entry = create_entry("Confirm Password", lock_icon, show="*")

    def reset_inputs():
        name_entry.delete(0, "end")
        email_entry.delete(0, "end")
        password_entry.delete(0, "end")
        confirm_password_entry.delete(0, "end")

    def register():
        name = name_entry.get().strip()
        email = email_entry.get().strip()
        password = password_entry.get()
        confirm_password = confirm_password_entry.get()

        if not name and not email and not password and not confirm_password:
            messagebox.showwarning("Missing Information", "Please fill in all fields.")
            name_entry.focus()
        elif not name:
            messagebox.showwarning("Invalid Name", "Please enter your full name.")
            name_entry.focus()
        elif not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email):
            messagebox.showwarning("Invalid Email", "Please enter a valid email address.")
            email_entry.focus()
        elif len(password) < 8:
            messagebox.showwarning("Password Error", "Password must contain at least 8 characters.")
            password_entry.focus()
        elif password != confirm_password:
            messagebox.showwarning("Password Error", "Passwords do not match.")
            password_entry.focus()
        else:
            if save_user(name, email, password):
                messagebox.showinfo("Create Account", f"Account created for {name}.")
                reset_inputs()
            else:
                messagebox.showwarning("Email Already Registered", "This email address is already in use.")
                email_entry.focus()

    # ctk.CTkButton(
    #     form,
    #     text="CREATE ACCOUNT",
    #     fg_color=PURPLE,
    #     hover_color="#8218C3",
    #     height=45,
    #     width=330,
    #     corner_radius=8,
    #     command=register,
    # ).pack(pady=(25, 0))

    register_button = ctk.CTkButton(
        right_frame,
        text="CREATE ACCOUNT",
        fg_color=PURPLE,
        hover_color="#8218C3",
        height=62,
        corner_radius=12,
        command=register,
    )
    register_button.pack(side="left", padx=60, pady=(28, 20))

    reset_button = ctk.CTkButton(
        right_frame,
        text="RESET",
        fg_color=PURPLE,
        hover_color="#8218C3",
        height=62,
        corner_radius=12,
        command=reset_inputs,
    )
    reset_button.pack(side="right", padx=60, pady=(28, 20))

    login_frame = ctk.CTkFrame(
        right_frame,
        fg_color="transparent")
    login_frame.pack(pady=5)
    login_label = ctk.CTkLabel(
        login_frame,
        text="Already have an account?",
        font=("Arial", 16),
        text_color=TEXT,

    )
    login_label.pack(side="left", padx=5)

    login_button = ctk.CTkButton(
        login_frame,
        text="LOGIN",
        text_color=PURPLE,
        command=show_login,
        font=("Arial", 16, "bold"),
        fg_color="transparent", hover=False,
        width=55
    )
    login_button.pack(side="left")

    def save_user(name, email, password):
        user_file = Path(__file__).resolve().parent / "user.json"

        try:
            with user_file.open("r", encoding="utf-8") as file:
                users = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            users = {}

        if not isinstance(users, dict):
            users = {}

        email_key = email.lower()
        if email_key in users:
            return False

        users[email_key] = {"name": name, "password": password}

        try:
            with user_file.open("w", encoding="utf-8") as file:
                json.dump(users, file, indent=4)
        except OSError as error:
            messagebox.showerror("Save Error", f"Could not save the account: {error}")
            return False

        print("User saved!")
        return True

    main_frame.bind("<Return>", lambda event: register())
    main_frame.bind("<Escape>", lambda event: reset_inputs())
    main_frame.bind("<Configure>", lambda event: main_frame.focus_set())

    return main_frame