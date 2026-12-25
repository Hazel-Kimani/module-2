from tkinter import messagebox, ttk
from datetime import date
from itertools import count
import customtkinter as ctk
import re
from PIL import Image

# Window settings
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


# System colors
BG = ("#F1F5F9", "#0F172A")
NAVY = "#142D4E"
BLUE = "#2563EB"
WHITE = "#FFFFFF"
BLUE_HOVER = "#1D4ED8"
TEXT = ("#334155", "#E2E8F0")
BORDER = ("#CBD5E1", "#475569")
HEADING = ("#142D4E", "#F1F5F9")
CARD = ("#FFFFFF", "#1E293B")
ROW = ("#F1F5F9", "#273449")
FIELD_BG = ("#F8FAFC", "#0F172A")
MUTED = ("#64748B", "#94A3B8")
WHITE = "#FFFFFF"
PURPLE = "#5422C9"
GREEN = "#16A34A"
RED = "#DC2626"

COURSES = [ "Scratch", "Python", "Web Developement", "JavaScript"]


window = ctk.CTk()
window.geometry("1250x800")
window.minsize(1050, 700)
window.title("Phoenix Enterprises - Management System")
window.configure(fg_color=BG)

members = []
editing_member_id = None
next_member_id = count(1)

# Load icons
def load_icon(filename, size=(22, 22)):
    try:
        image = Image.open(f"images/{filename}").convert("RGBA")

        return ctk.CTkImage(light_image=image, dark_image=image, size=size)

    except (FileNotFoundError, OSError) as error:
        print(f"Icon not loaded: {filename}")
        print(error)
        return None


icons = {
    "dashboard": load_icon("dashboard.png"),
    "register": load_icon("user-plus.png"),
    "members": load_icon("users.png"),
    "courses": load_icon("book-open.png"),
    "reports": load_icon("report.png"),
    "settings": load_icon("settings.png"),
    "user": load_icon("circle-user.png"),
    "save": load_icon("save-white.png"),
    "refresh": load_icon("rotate-cw.png"),
    "trash": load_icon("trash.png"),
    "edit": load_icon("user-pen.png"),
    "export": load_icon("download.png"),
    "import": load_icon("cloud-download.png"),
    "card_members":load_icon("users-purple.png"),
    "card_active": load_icon("user-check.png"),
    "card_courses": load_icon("book-open-blue.png"),
    "card_today": load_icon("users-plus-orange.png"),
}


# General helpers
def make_title(parent, text, subtitle=None):
    ctk.CTkLabel(
        parent, text=text, font=("Arial", 25, "bold"), text_color=HEADING
    ).pack(anchor="w", padx=22, pady=(20, 2))

    if subtitle:
        ctk.CTkLabel(parent, text=subtitle, font=("Arial", 13), text_color=MUTED).pack(
            anchor="w", padx=22, pady=(0, 15)
        )


def make_card(parent, title, value, color, icon_name=None):
    card = ctk.CTkFrame(parent, corner_radius=12, fg_color=CARD)
    card.pack(side="left", fill="both", expand=True, padx=7, pady=7)
    top = ctk.CTkFrame(card, fg_color="transparent")
    top.pack(fill="x", padx=16, pady=(15, 5))

    if icon_name and icons.get(icon_name):
        ctk.CTkLabel(top, text="", image=icons[icon_name]).pack(side="left")

    ctk.CTkLabel(top, text=title, font=("Arial", 13, "bold"), text_color=MUTED).pack(
        side="left", padx=8
    )

    card.value_label = ctk.CTkLabel(
        card, text=str(value), font=("Arial", 30, "bold"), text_color=color
    )
    card.value_label.pack(anchor="w", pady=(0, 15), padx=18)

    return card


# Main frame
header = ctk.CTkFrame(window, height=72, corner_radius=0, fg_color=NAVY)
header.pack(fill="x")
header.pack_propagate(False)

brand_frame = ctk.CTkFrame(header, fg_color="transparent")
brand_frame.pack(side="left", padx=25, pady=12)


ctk.CTkLabel(
    brand_frame, text="</>", font=("Arial", 25, "bold"), text_color="#A78BFA"
).pack(side="left", padx=(0, 12))

ctk.CTkLabel(
    brand_frame, text="Phoenix Enterprises", font=("Arial", 21, "bold"), text_color=WHITE
).pack(side="left")
ctk.CTkLabel(
    header,
    text= "MANGEMENT SYSTEM",
    font=("Arial", 13, "bold"),
    text_color="#CBD5E1",
).pack(side="right", padx=25)

main = ctk.CTkFrame(window, fg_color="transparent")
main.pack(fill="both", expand=True, padx=15, pady=15)


def frame_container(
    master,
    width=200,
    f_color="transparent",
    c_radius=0,
    side="top",
    fill="both",
    padx=0,
    pady=0,
    expand=False,
):
    frame = ctk.CTkFrame(master, width=width, fg_color=f_color, corner_radius=c_radius)

    frame.pack(side=side, expand=expand, fill=fill, padx=padx, pady=pady)

    return frame


sidebar = frame_container(main, 205, NAVY, 12, "left", "y", (0, 15))
sidebar.pack_propagate(False)

ctk.CTkLabel(
    sidebar, text="Main Menu", font=("Arial", 16, "bold"), text_color="#CBD5E1"
).pack(anchor="w", padx=22, pady=(28, 18))

content = frame_container(
    main, f_color="transparent", side="left", fill="both", expand=True
)


# pages
dashboard_page = ctk.CTkFrame(content, fg_color="transparent")
registration_page = ctk.CTkFrame(content, fg_color="transparent")
members_page = ctk.CTkFrame(content, fg_color="transparent")
courses_page = ctk.CTkFrame(content, fg_color="transparent")
reports_page = ctk.CTkFrame(content, fg_color="transparent")
settings_page = ctk.CTkFrame(content, fg_color="transparent")

nav_buttons = {}
nav_items = [
    ("Dashboard", "dashboard"),
    ("Register members", "register"),
    ("Members", "members"),
    ("Courses", "courses"),
    ("Reports", "reports"),
    ("Settings", "settings"),
]


for label, icon_key in nav_items:
    btn = ctk.CTkButton(
        sidebar,
        text=label,
        image=icons.get(icon_key),
        compound="left",
        anchor="w",
        height=46,
        fg_color="transparent",
        hover_color="#23466F",
        text_color=WHITE,
        font=("Arial", 14, "bold"),
    )
    btn.pack(fill="x", padx=12, pady=5)
    nav_buttons[label] = btn

ctk.CTkLabel(
    sidebar, text="PHOENIX ENTERPRISES", font=("Arial", 10), text_color="#94A3BB"
).pack(side="bottom", pady=18)

# Dashboard page
make_title(
    dashboard_page,
    "Dashboard Overview",
    "A quick summary of your Member registrations",
)

stats_frame = ctk.CTkFrame(dashboard_page, fg_color="transparent")
stats_frame.pack(fill="x", padx=15, pady=8)

total_card = make_card(stats_frame, "Total Members", 0, PURPLE, "card_members")
active_card = make_card(stats_frame, "Active Members", 0, GREEN, "card_active")
course_card = make_card(stats_frame, "Courses Offered", 0, BLUE, "card_courses")
new_card = make_card(stats_frame, "Registered Today", 0, "#EA580C", "card_today")

recent_frame = ctk.CTkFrame(dashboard_page, fg_color=CARD, corner_radius=12)
recent_frame.pack(fill="x", padx=22, pady=15)

recent_header = ctk.CTkFrame(recent_frame, fg_color="transparent")
recent_header.pack(fill="x", padx=18, pady=15)


ctk.CTkLabel(
    recent_header, text="Recent members", font=("Arial", 19, "bold"), text_color=HEADING
).pack(side="left")


ctk.CTkButton(
    recent_header, text="View All", font=("Arial", 19, "bold"), text_color=WHITE, width=100, height=32,
    fg_color=BLUE, hover_color=BLUE_HOVER,
    command=lambda: show_page("Members")
).pack(side="right")

recent_list = ctk.CTkFrame(recent_frame, fg_color="transparent")
recent_list.pack(fill="both", expand=True,  padx=18, pady=(0,15))

def refresh_dashboard():
    total = len(members)
    active = sum(1 for s in members if s["status"] == "Active")
    today = date.today().isoformat()
    registered_today = sum(1 for s in members if s["date_registered"] == today)
    total_card.value_label.configure(text=str(total))
    active_card.value_label.configure(text=str(active))
    course_card.value_label.configure(text=str(len(COURSES)))
    new_card.value_label.configure(text=str(registered_today))

    for widget in recent_list.winfo_children():
        widget.destroy()

    if not members:
        ctk.CTkLabel(
            recent_list,
            text="No members registered",
            font=("Arial", 14, "bold"),
            text_color=MUTED,
        ).pack(pady=25)
        return

    for member in members[-5:][::-1]:
        row = ctk.CTkFrame(recent_list, fg_color=ROW, corner_radius=8)
        row.pack(pady=4, fill="x")
        ctk.CTkLabel(
            row, text=member["name"], font=("Arial", 14, "bold"), text_color=HEADING
        ).pack(pady=10, padx=12, side="left")
        ctk.CTkLabel(
            row, text=member["course"], font=("Arial", 13), text_color=MUTED
        ).pack(padx=12, side="left")
        ctk.CTkLabel(
            row,
            text=member["status"],
            font=("Arial", 12, "bold"),
            text_color=GREEN if member["status"] == "Active" else RED,
        ).pack(padx=12, side="right")

# Registration page
reg_card = ctk.CTkFrame(registration_page, fg_color=CARD, corner_radius=12)
reg_card.pack(fill="both", padx=8, pady=8)

make_title(
    reg_card,
    "Register New Member",
    "Enter the Member's details below.",
)

form  = ctk.CTkFrame(reg_card, fg_color="transparent")
form.pack(fill="x", padx=25,pady=10)
form.grid_columnconfigure((0,1),weight=1)

def add_field(label, row, col, placeholder="", values=None):
    field = ctk.CTkFrame(form, fg_color="transparent")
    field.grid(row=row, column =col, sticky="ew", padx=10, pady=9)

    ctk.CTkLabel(
    field, text=label, font=("Arial", 13, "bold"), text_color=HEADING
    ).pack(anchor="w", pady=(0, 6))


    if values is not None:
        widget = ctk.CTkComboBox(
            field, values = values, height=42, corner_radius=8, border_color=BORDER, font=("Arial", 13)
        )
        widget.set("Select course")
    
    else:
        widget=ctk.CTkEntry(
            field, height=42, corner_radius=8, border_color=BORDER, font=("Arial", 13), placeholder_text=placeholder
        )


    widget.pack(fill="x")
    return widget


name_entry =add_field("Full Name", 0,0, "Enter Member name")
email_entry =add_field("Email Address", 0,1, "Enter email address")
phone_entry =add_field("Phone Number", 1,0, "Enter phone number")
course_combo =add_field("Select Course", 1,1, values =COURSES)


gender_box = ctk.CTkFrame(form, fg_color="transparent")
gender_box.grid(row=2, column =0, sticky="ew", padx=10, pady=9)


ctk.CTkLabel(
    gender_box, text="Gender", font=("Arial", 13, "bold"), text_color=HEADING
    ).pack(anchor="w", pady=(0, 8))


gender_var = ctk.StringVar(value="Male")

gender_options = ctk.CTkFrame(gender_box, fg_color="transparent")
gender_options.pack(anchor="w")

ctk.CTkRadioButton(gender_options, text="Male", variable=gender_var, value="Male").pack(side ="left",padx=(0,18))
ctk.CTkRadioButton(gender_options, text="Female", variable=gender_var, value="Female").pack(side ="left")

status_box = ctk.CTkFrame(form, fg_color="transparent")
status_box.grid(row=2, column =1, sticky="ew", padx=10, pady=9)

ctk.CTkLabel(
    status_box, text= "Member Status", font=("Arial", 13, "bold"), text_color=HEADING
    ).pack(anchor="w", pady=(0, 8))

status_var = ctk.StringVar(value="Active")

ctk.CTkSegmentedButton(status_box, values =["Active","Inactive"], variable=status_var, selected_color=BLUE, selected_hover_color=BLUE_HOVER).pack(anchor ="w")

form_buttons = ctk.CTkFrame(reg_card, fg_color="transparent")
form_buttons.pack(anchor="e" ,padx=28, pady=25)

def reset_form():
    global editing_member_id
    name_entry.delete(0, "end")
    email_entry.delete(0, "end")
    phone_entry.delete(0, "end")
    course_combo.set("Select course")
    gender_var.set("Male")
    status_var.set("Active")
    editing_member_id = None
    submit_button.configure(text="Register Member")
    cancel_edit_button.pack_forget()


def validate_form():
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    phone = phone_entry.get().strip()
    course = course_combo.get().strip()

    if not all((name, email, phone, course)):
        messagebox.showwarning("Missing Information", "Please fill in all fields")
        return None

    if course not in COURSES:
        messagebox.showwarning(
            "Invalid Course", "Please select a course from the list."
        )
        return None

    if any(m["email"].lower() == email.lower() for m in members if m["id"] != editing_member_id):
        messagebox.showwarning("Duplicate Email", "This email address is already registered.")
        return None

    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    if not re.match(pattern, email):
        messagebox.showwarning("Invalid Email", "Please enter a valid email address.")
        return None

    phone_pattern = r"^(?:\+254|254|0)(?:7|1)\d{8}$"

    if not re.match(phone_pattern, phone):
        messagebox.showwarning(
            "Invalid Phone", "Phone number should contain digits (and an optional +)."
        )
        return None

    return {
        "name": name,
        "email": email,
        "phone": phone,
        "course": course,
        "gender": gender_var.get(),
        "status": status_var.get(),
    }

def save_member():
    global editing_member_id

    data = validate_form()
    if data is None:
        return

    if editing_member_id is None:
        data["id"] = next(next_member_id)
        data["date_registered"] = date.today().isoformat()

        members.append(data)
        display_members()

        messagebox.showinfo(
            "Registration Successful", f"{data['name']} has been registered"
        )

        print(members)

    else:

        for member in members:
            if member["id"] == editing_member_id:
                member.update(data)
                break
        display_members()
        messagebox.showinfo("updated", "Member details updated successfully")

    reset_form()
    refresh_dashboard()

submit_button =ctk.CTkButton(
    form_buttons, text="Register Member", font=("Arial", 13, "bold"), text_color=WHITE, width=180, height=42,
    fg_color=BLUE, hover_color=BLUE_HOVER, image= icons.get("save"), compound = "left",
    command=save_member
)
submit_button.pack(side="left", padx =5)

clear_button =ctk.CTkButton(
    form_buttons, text="Clear Form", text_color=WHITE, width=140, height=42,
    fg_color="#64748B", hover_color="#475569", image= icons.get("refresh"), compound = "left",
    command=reset_form
)
clear_button.pack(side="left", padx =5)

# will be hidden untill there is an existing record for editting

cancel_edit_button = ctk.CTkButton(
    form_buttons,
    text="Cancel Edit",
    text_color=HEADING,
    width=120,
    height=42,
    fg_color=("#E2E8F0", "#334155"),
    hover_color=("#CBD5E1", "#475569"),
    command=reset_form,
)
# cancel_edit_button.pack(side="left", padx =5)



# members Page

members_card = ctk.CTkFrame(members_page, fg_color=CARD, corner_radius=12)
members_card.pack(fill="both", expand=True,  padx=8, pady=8)

make_title(
    members_card,
    "members Records",
    "Search, filter, view, edit, export or remove Member records.",
)



toolbar = ctk.CTkFrame(members_card, fg_color="transparent")
toolbar.pack(fill="x", padx=20, pady=8)

search_entry =ctk.CTkEntry(
            toolbar, width=270, height=38, corner_radius=8,  font=("Arial", 13), placeholder_text="Search name, email and phone..."
        )
search_entry.pack(side="left", padx= (0,10))


course_filter = ctk.CTkComboBox(
            toolbar, values = ["All Courses"] + COURSES,  width=175, height=38, )


course_filter.set("All Courses")
course_filter.pack(side="left", padx= 5)




status_filter = ctk.CTkComboBox(
            toolbar, values = ["All Statuses", "Active", "Inactive"] ,  width=145, height=38, )


status_filter.set("All Statuses")
status_filter.pack(side="left", padx= 5)



table_holder = ctk.CTkFrame(members_card, fg_color=CARD, corner_radius= 14, border_width=1, border_color=BORDER)

table_holder.pack(fill="both", padx=18, pady=10, expand =True)

# tree_style
columns = ("ID", "Name", "Email", "Phone", "Course", "Gender", "Status", "Date")
Member_table = ttk.Treeview(
    table_holder, columns=columns, show="headings", height=5
)


for col in columns:
 Member_table.heading(col, text=col)
 Member_table.column(col, width=110)

table_scroll = ctk.CTkScrollbar(
    table_holder,
    orientation="vertical",
    command = Member_table.yview
)


Member_table.configure(yscrollcommand=table_scroll.set)
Member_table.pack(side="left", fill="both", expand = True)
table_scroll.pack(side="right", fill="y")


def display_members():
    for row in Member_table.get_children():
        Member_table.delete(row)

    query = search_entry.get().strip().lower() if "search_entry" in globals() else ""
    course = course_filter.get() if "course_filter" in globals() else "All Courses"
    status = status_filter.get() if "status_filter" in globals() else "All Statuses"

    for member in members:
        searchable = " ".join(str(member[key]) for key in ("name", "email", "phone")).lower()
        if query and query not in searchable:
            continue
        if course != "All Courses" and member["course"] != course:
            continue
        if status != "All Statuses" and member["status"] != status:
            continue

        Member_table.insert(
            "", "end",
            values=(
                member["id"], member["name"], member["email"], member["phone"],
                member["course"], member["gender"], member["status"], member["date_registered"],
            ),
        )


def edit_selected_member():
    global editing_member_id
    selected = Member_table.selection()
    if not selected:
        messagebox.showwarning("No Selection", "Please select a member to edit.")
        return
    member_id = Member_table.item(selected[0], "values")[0]
    member = next((m for m in members if str(m["id"]) == str(member_id)), None)
    if member is None:
        return

    editing_member_id = member["id"]
    name_entry.delete(0, "end")
    name_entry.insert(0, member["name"])
    email_entry.delete(0, "end")
    email_entry.insert(0, member["email"])
    phone_entry.delete(0, "end")
    phone_entry.insert(0, member["phone"])
    course_combo.set(member["course"])
    gender_var.set(member["gender"])
    status_var.set(member["status"])
    submit_button.configure(text="Update Member")
    cancel_edit_button.pack(side="left", padx=5)
    show_page("Register Members")


def delete_selected_member():
    selected = Member_table.selection()
    if not selected:
        messagebox.showwarning("No Selection", "Please select a member to delete.")
        return
    member_id = Member_table.item(selected[0], "values")[0]
    member = next((m for m in members if str(m["id"]) == str(member_id)), None)
    if member is None:
        return
    if messagebox.askyesno("Delete Member", f"Delete {member['name']}?"):
        members.remove(member)
        display_members()
        refresh_dashboard()


ctk.CTkButton(
    toolbar, text="Edit", width=80, height=38,
    fg_color=BLUE, hover_color=BLUE_HOVER, text_color=WHITE,
    image=icons.get("edit"), compound="left", command=edit_selected_member
).pack(side="right", padx=5)

ctk.CTkButton(
    toolbar, text="Delete", width=90, height=38,
    fg_color=RED, hover_color="#B91C1C", text_color=WHITE,
    image=icons.get("trash"), compound="left", command=delete_selected_member
).pack(side="right", padx=5)

search_entry.bind("<KeyRelease>", lambda _event: display_members())
course_filter.configure(command=lambda _choice: display_members())
status_filter.configure(command=lambda _choice: display_members())
Member_table.bind("<Double-1>", lambda _event: edit_selected_member())










# Additional management pages
make_title(courses_page, "Courses", "Courses available for member registration")
courses_frame = ctk.CTkScrollableFrame(courses_page, fg_color=CARD, corner_radius=12)
courses_frame.pack(fill="both", expand=True, padx=22, pady=10)
for course in COURSES:
    course_row = ctk.CTkFrame(courses_frame, fg_color=ROW, corner_radius=8)
    course_row.pack(fill="x", padx=10, pady=5)
    ctk.CTkLabel(course_row, text=course, font=("Arial", 14, "bold"), text_color=HEADING).pack(side="left", padx=15, pady=12)

make_title(reports_page, "Reports", "Summary of member records")
reports_frame = ctk.CTkFrame(reports_page, fg_color=CARD, corner_radius=12)
reports_frame.pack(fill="both", expand=True, padx=22, pady=10)
reports_text = ctk.CTkTextbox(reports_frame, font=("Arial", 14), fg_color=FIELD_BG)
reports_text.pack(fill="both", expand=True, padx=15, pady=15)

def refresh_reports():
    active = sum(1 for member in members if member["status"] == "Active")
    inactive = len(members) - active
    lines = [
        "Phoenix Enterprises - Member Report",
        "",
        f"Total members: {len(members)}",
        f"Active members: {active}",
        f"Inactive members: {inactive}",
        "",
        "Members by course:",
    ]
    for course in COURSES:
        count_in_course = sum(1 for member in members if member["course"] == course)
        lines.append(f"- {course}: {count_in_course}")
    reports_text.configure(state="normal")
    reports_text.delete("1.0", "end")
    reports_text.insert("1.0", "\n".join(lines))
    reports_text.configure(state="disabled")

make_title(settings_page, "Settings", "Customize the application appearance")
settings_card = ctk.CTkFrame(settings_page, fg_color=CARD, corner_radius=12)
settings_card.pack(fill="x", padx=22, pady=10)
ctk.CTkLabel(settings_card, text="Appearance", font=("Arial", 14, "bold"), text_color=HEADING).pack(anchor="w", padx=20, pady=(15, 5))
appearance_switch = ctk.CTkSegmentedButton(
    settings_card,
    values=["Light", "Dark"],
    command=lambda mode: ctk.set_appearance_mode(mode.lower()),
)
appearance_switch.set("Light")
appearance_switch.pack(anchor="w", padx=20, pady=(5, 20))

# Navigation
def show_page(page_name):
    for frame in (
        dashboard_page,
        registration_page,
        members_page,
        courses_page,
        reports_page,
        settings_page,
    ):
        frame.pack_forget()

    pages = {
        "Dashboard": dashboard_page,
        "Register Members": registration_page,
        "Members": members_page,
        "Courses": courses_page,
        "Reports": reports_page,
        "Settings": settings_page,
    }

    if page_name not in pages:
        messagebox.showwarning("Unknown Page", f"Page '{page_name}' is not available.")
        return

    pages[page_name].pack(fill="both", expand=True)

    for name, button in nav_buttons.items():
        button_page = nav_page_names.get(name)
        button.configure(
            fg_color=BLUE if button_page == page_name else "transparent",
            hover_color=BLUE_HOVER if button_page == page_name else "#23466F",
        )

    if page_name == "Members":
        display_members()
    elif page_name == "Dashboard":
        refresh_dashboard()
    elif page_name == "Reports":
        refresh_reports()


nav_page_names = {
    "Dashboard": "Dashboard",
    "Register members": "Register Members",
    "Members": "Members",
    "Courses": "Courses",
    "Reports": "Reports",
    "Settings": "Settings",
}

for label, button in nav_buttons.items():
    page_name = nav_page_names[label]
    button.configure(command=lambda page=page_name: show_page(page))

display_members()
refresh_dashboard()
show_page("Dashboard")


window.mainloop()