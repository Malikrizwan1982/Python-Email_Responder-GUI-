import customtkinter as ctk
from app.ui.dashboard import Dashboard


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Email SaaS AI Platform")
        self.geometry("1400x800")

        self.dashboard = Dashboard(self)
        self.dashboard.pack(fill="both", expand=True)


if __name__ == "__main__":
    app = App()
    app.mainloop()