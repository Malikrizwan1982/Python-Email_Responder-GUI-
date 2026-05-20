import customtkinter as ctk
import threading

from app.core.email_client import EmailClient
from app.core.ai import summarize


class Dashboard(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        self.client = EmailClient()
        self.emails = []

        self.build_ui()
        self.load_today()

    def build_ui(self):

        self.grid_columnconfigure(1, weight=2)
        self.grid_columnconfigure(2, weight=3)
        self.grid_rowconfigure(0, weight=1)

        # LEFT
        self.left = ctk.CTkScrollableFrame(self, width=300)
        self.left.grid(row=0, column=0, sticky="nswe")

        # CENTER
        self.center = ctk.CTkTextbox(self)
        self.center.grid(row=0, column=1, sticky="nswe", padx=10)

        # RIGHT
        self.right = ctk.CTkTextbox(self)
        self.right.grid(row=0, column=2, sticky="nswe", padx=10)

    def load_today(self):
        self.emails = self.client.fetch_today()
        self.render_list()

    def render_list(self):

        for w in self.left.winfo_children():
            w.destroy()

        for i, mail in enumerate(self.emails):

            btn = ctk.CTkButton(
                self.left,
                text=mail["subject"][:40],
                anchor="w",
                command=lambda i=i: self.open_email(i)
            )
            btn.pack(fill="x", pady=4)

    def open_email(self, i):

        mail = self.emails[i]

        self.center.delete("1.0", "end")
        self.center.insert("end",
            f"FROM: {mail['from']}\n\n{mail['subject']}\n\n{mail['body']}"
        )

        self.right.delete("1.0", "end")
        self.right.insert("end", "Generating AI summary...")

        def run():
            summary = summarize(mail["subject"], mail["from"], mail["body"])

            self.right.delete("1.0", "end")
            self.right.insert("end", summary)

        threading.Thread(target=run).start()