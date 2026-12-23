from tkinter import ttk

import customtkinter as ctk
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
    ).pack(anchor="w", pady=(0, 15), padx=18)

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
    fg_color=BLUE, hover_color=BLUE_HOVER
).pack(side="right")

recent_list = ctk.CTkFrame(recent_frame, fg_color="transparent")
recent_list.pack(fill="both", expand=True,  padx=18, pady=(0,15))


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



submit_button =ctk.CTkButton(
    form_buttons, text="Register members", font=("Arial", 13, "bold"), text_color=WHITE, width=180, height=42,
    fg_color=BLUE, hover_color=BLUE_HOVER, image= icons.get("save"), compound = "left"
)
submit_button .pack(side="left", padx =5)

clear_button =ctk.CTkButton(
    form_buttons, text="Clear Form", text_color=WHITE, width=140, height=42,
    fg_color="#64748B", hover_color="#475569", image= icons.get("refresh"), compound = "left"
)
clear_button.pack(side="left", padx =5)

# will be hidden untill there is an existing record for editting
cancel_edit_button =ctk.CTkButton(
    form_buttons, text="Cancel Edit", text_color=HEADING, width=120, height=42,
   fg_color=("#E2E8F0", "#334155"), hover_color=("#CBD5E1", "#475569"),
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


Member_table.pack(side="left", fill="both", expand = True)
table_scroll.pack(side="right", fill="y")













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

    pages[page_name].pack(fill="both", expand=True)

    for name, button in nav_buttons.items():
        button.configure(
            fg_color=BLUE if name == page_name else "transparent",
            hover_color=BLUE_HOVER if name == page_name else "#23466F",
        )


    # if page_name =="Dashboard":



show_page("Register Members")


window.mainloop()