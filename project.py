import random
import tkinter as tk

import customtkinter as ctk

ACCENT = "#FF7A45"
HOVER = "#E5622F"
BG = "#10171F"
CARD = "#1B2633"
MUTED = "#9FB0C3"

MODULES = [
    ("Python basics", "Variables, loops and functions."),
    ("Working with tables", "Store player records in lists and tables."),
    ("Getting stats", "Load season numbers from a file or API."),
    ("Web data", "Collect stats from sites that allow it."),
    ("Cleaning", "Fix missing values, names and types."),
    ("Fast calculations", "Use NumPy and pandas on large tables."),
    ("Visuals", "Compare players with graphs."),
    ("Court maps", "Plot where shots are taken and made."),
    ("Forecasts and dashboards", "Simple models on one screen."),
    ("Capstone", "Build and publish your own stats project."),
]


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Hoops Data Lab")
        self.geometry("620x760")
        self.minsize(560, 680)
        self.configure(fg_color=BG)
        self.done = [tk.BooleanVar() for _ in MODULES]

        ctk.CTkLabel(self, text="HOOPS DATA LAB", text_color=ACCENT,
                     font=("Arial", 32, "bold")).pack(pady=(18, 0))
        ctk.CTkLabel(self, text="Learn Python by exploring basketball numbers",
                     text_color=MUTED, font=("Arial", 14)).pack()

        tabs = ctk.CTkTabview(self, fg_color=BG,
                              segmented_button_selected_color=ACCENT,
                              segmented_button_selected_hover_color=HOVER)
        tabs.pack(fill="both", expand=True, padx=16, pady=8)
        self.build_course(tabs.add("Course"))
        self.build_chart(tabs.add("Shot chart"))

    # ---------- course tab ----------
    def build_course(self, parent):
        self.progress_label = ctk.CTkLabel(parent, text="")
        self.progress_label.pack()
        self.progress = ctk.CTkProgressBar(parent, progress_color=ACCENT)
        self.progress.pack(fill="x", padx=12, pady=(0, 8))

        frame = ctk.CTkScrollableFrame(parent, fg_color="transparent")
        frame.pack(fill="both", expand=True)

        for number, ((name, detail), var) in enumerate(zip(MODULES, self.done), 1):
            card = ctk.CTkFrame(frame, fg_color=CARD, corner_radius=12)
            card.pack(fill="x", padx=4, pady=4)
            card.grid_columnconfigure(1, weight=1)

            ctk.CTkLabel(card, text=f"{number:02}", text_color=ACCENT,
                         font=("Arial", 22, "bold")).grid(
                row=0, column=0, rowspan=2, padx=14, pady=8)
            ctk.CTkLabel(card, text=name, font=("Arial", 15, "bold")).grid(
                row=0, column=1, sticky="w", pady=(6, 0))
            ctk.CTkLabel(card, text=detail, text_color=MUTED).grid(
                row=1, column=1, sticky="w", pady=(0, 6))
            ctk.CTkCheckBox(card, text="Done", width=70, variable=var,
                            fg_color=ACCENT, hover_color=HOVER,
                            command=self.update_progress).grid(
                row=0, column=2, rowspan=2, padx=10)
        self.update_progress()

    def update_progress(self):
        count = sum(v.get() for v in self.done)
        self.progress.set(count / len(MODULES))
        self.progress_label.configure(
            text=f"{count} of {len(MODULES)} modules completed")

    # ---------- shot chart tab ----------
    def build_chart(self, parent):
        self.canvas = tk.Canvas(parent, width=500, height=470,
                                bg=CARD, highlightthickness=0)
        self.canvas.pack(pady=8)
        self.result = ctk.CTkLabel(parent, text="", font=("Arial", 15))
        self.result.pack()
        ctk.CTkButton(parent, text="Generate new sample game",
                      fg_color=ACCENT, hover_color=HOVER,
                      command=self.draw_shots).pack(pady=8)
        self.draw_shots()

    def draw_court(self):
        c = self.canvas
        line = {"outline": MUTED, "width": 2}
        c.create_rectangle(20, 20, 480, 450, **line)          # half court
        c.create_rectangle(175, 20, 325, 205, **line)         # paint
        c.create_oval(190, 145, 310, 265, **line)             # free throw circle
        c.create_oval(238, 50, 262, 74, outline=ACCENT, width=3)  # hoop
        c.create_line(215, 47, 285, 47, fill=MUTED, width=3)  # backboard
        # three-point line
        c.create_line(50, 20, 50, 140, fill=MUTED, width=2)
        c.create_line(450, 20, 450, 140, fill=MUTED, width=2)
        c.create_arc(50, -60, 450, 340, start=180, extent=180,
                     style="arc", **line)

    def draw_shots(self):
        """Random practice data, not real player statistics."""
        self.canvas.delete("all")
        self.draw_court()
        made = total = 0
        while total < 60:
            x, y = random.randint(30, 470), random.randint(30, 440)
            distance = ((x - 250) ** 2 + (y - 62) ** 2) ** 0.5
            # keep most shots within normal range
            if distance > 300 or distance < 15:
                continue
            total += 1
            if random.random() < max(0.2, 0.75 - distance / 500):
                made += 1
                self.canvas.create_oval(x - 6, y - 6, x + 6, y + 6,
                                        fill="#3DDC97", outline="")
            else:
                self.canvas.create_text(x, y, text="✕", fill="#FF5C6C",
                                        font=("Arial", 13, "bold"))
        self.result.configure(
            text=f"Sample data: {made}/{total} made ({made / total:.0%})  "
                 "● made   ✕ missed")


if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    App().mainloop()