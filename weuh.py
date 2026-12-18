import tkinter as tk
import customtkinter as ctk
from tkinter import messagebox

# Set modern look and feel
ctk.set_appearance_mode("light")  # Light mode matches the image theme
ctk.set_default_color_theme("blue")

class LoginSystem(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Configure Main Window
        self.title("Login System")
        self.geometry("480x620")
        self.resizable(False, False)
        self.configure(fg_color="#F2F4F7") # Soft gray outer background

        # --- Top Header Banner ---
        # Mimics the blue gradient/solid background area
        self.header_frame = ctk.CTkFrame(self, height=160, corner_radius=0, fg_color="#2A75D3")
        self.header_frame.pack(fill="x", side="top")
        self.header_frame.pack_propagate(False)

        # Profile Icon Placeholder (Using Unicode character or basic geometry)
        self.icon_label = ctk.CTkLabel(
            self.header_frame, 
            text="👤", 
            font=("Arial", 46),
            text_color="#FFFFFF"
        )
        self.icon_label.pack(pady=(20, 5))

        # Main Title Header
        self.title_label = ctk.CTkLabel(
            self.header_frame, 
            text="LOGIN SYSTEM", 
            font=("Arial", 24, "bold"), 
            text_color="#FFFFFF"
        )
        self.title_label.pack()

        # Subtitle Header
        self.subtitle_label = ctk.CTkLabel(
            self.header_frame, 
            text="Welcome! Please log in to continue", 
            font=("Arial", 12), 
            text_color="#E0E6ED"
        )
        self.subtitle_label.pack(pady=(0, 15))

        # --- Main Form Content Frame ---
        self.form_frame = ctk.CTkFrame(self, fg_color="#FFFFFF", corner_radius=12, border_width=1, border_color="#E2E8F0")
        self.form_frame.pack(fill="both", expand=True, padx=20, pady=(20, 20))

        # --- Username Input Section ---
        self.username_label = ctk.CTkLabel(
            self.form_frame, 
            text=("👤  Username"),
            font=("Arial", 14, "bold"), 
            text_color="#1E293B",
            anchor="w"
        )
        self.username_label.pack(fill="x", padx=25, pady=(20, 5))

        self.username_entry = ctk.CTkEntry(
            self.form_frame, 
            placeholder_text="Enter your username", 
            height=40, 
            border_color="#3B82F6", 
            border_width=1,
            fg_color="#FFFFFF",
            text_color="#000000"
        )
        self.username_entry.pack(fill="x", padx=25, pady=(0, 15))

        # --- Password Input Section ---
        self.password_label = ctk.CTkLabel(
            self.form_frame, 
            text="🔒  Password", 
            font=("Arial", 14, "bold"), 
            text_color="#1E293B",
            anchor="w"
        )
        self.password_label.pack(fill="x", padx=25, pady=(5, 5))

        # Password Entry Inner Layout Container for the entry and eye button
        self.pass_container = ctk.CTkFrame(self.form_frame, fg_color="transparent")
        self.pass_container.pack(fill="x", padx=25, pady=(0, 15))

        self.password_entry = ctk.CTkEntry(
            self.pass_container, 
            placeholder_text="••••••••", 
            show="•", 
            height=40, 
            border_color="#CBD5E1", 
            border_width=1,
            fg_color="#FFFFFF",
            text_color="#000000"
        )
        self.password_entry.pack(side="left", fill="x", expand=True)

        # Show/Hide Toggle Button
        self.password_hidden = True
        self.toggle_btn = ctk.CTkButton(
            self.pass_container, 
            text="👁 Show", 
            width=65, 
            height=38,
            fg_color="#F1F5F9", 
            text_color="#475569", 
            hover_color="#E2E8F0",
            command=self.toggle_password
        )
        self.toggle_btn.pack(side="right", padx=(5, 0))

        # --- Action Buttons ---
        # Login Button (Large Blue Action)
        self.login_btn = ctk.CTkButton(
            self.form_frame,
            text="➜  LOGIN", 
            font=("Arial", 14, "bold"), 
            height=45, 
            fg_color="#2563EB", 
            hover_color="#1D4ED8",
            command=self.handle_login
        )
        self.login_btn.pack(fill="x", padx=25, pady=(15, 10))

        # Clear & Exit Shared Row Container
        self.actions_row = ctk.CTkFrame(self.form_frame, fg_color="transparent")
        self.actions_row.pack(fill="x", padx=25, pady=5)

        self.clear_btn = ctk.CTkButton(
            self.actions_row, 
            text="⟳  CLEAR", 
            font=("Arial", 12, "bold"),
            height=38, 
            fg_color="#64748B", 
            hover_color="#475569",
            command=self.clear_fields
        )
        self.clear_btn.pack(side="left", fill="x", expand=True, padx=(0, 5))

        self.exit_btn = ctk.CTkButton(
            self.actions_row, 
            text="🚪  EXIT", 
            font=("Arial", 12, "bold"),
            height=38, 
            fg_color="#EF4444",
            hover_color="#DC2626",
            command=self.destroy
        )
        self.exit_btn.pack(side="right", fill="x", expand=True, padx=(5, 0))

        # --- Bottom Status / Info Alert Box ---
        self.status_box = ctk.CTkFrame(self.form_frame, fg_color="#F8FAFC", border_width=1, border_color="#E2E8F0", height=40)
        self.status_box.pack(fill="x", padx=25, pady=(20, 10))
        self.status_box.pack_propagate(False)

        self.status_label = ctk.CTkLabel(
            self.status_box, 
            text="ℹ  Please enter your username and password.", 
            font=("Arial", 11), 
            text_color="#64748B",
            anchor="w"
        )
        self.status_label.pack(fill="both", padx=10)

    def toggle_password(self):
        """Switches the visibility mode of the password entry field."""
        if self.password_hidden:
            self.password_entry.configure(show="")
            self.toggle_btn.configure(text="🔒 Hide")
            self.password_hidden = False
        else:
            self.password_entry.configure(show="•")
            self.toggle_btn.configure(text="👁 Show")
            self.password_hidden = True

    def clear_fields(self):
        """Clears content inside both inputs."""
        self.username_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)

    def handle_login(self):
        """Processes login attempts and triggers simple validation responses."""
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        if not username or not password:
            messagebox.showwarning("Input Error", "Please fill in all validation credentials.")
        else:
            # Add database authentication validation logic here
            messagebox.showinfo("Success", f"Welcome back, {username}!")

if _name_ == "_main_":
    app = LoginSystem()
    app.mainloop()