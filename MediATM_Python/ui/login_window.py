import customtkinter as ctk
from ui.dashboard_window import DashboardWindow


class LoginWindow(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)

        self.title("MediATM - Login")
        self.geometry("950x600")
        self.resizable(True, True)

        # Title
        title = ctk.CTkLabel(
            self,
            text="🩺 MediATM Login",
            font=("Arial", 26, "bold")
        )
        title.pack(pady=(30, 20))

        # Email
        email_label = ctk.CTkLabel(self, text="Email")
        email_label.pack()

        self.email_entry = ctk.CTkEntry(
            self,
            width=300,
            placeholder_text="Enter your email"
        )
        self.email_entry.pack(pady=10)

        # Password
        password_label = ctk.CTkLabel(self, text="Password")
        password_label.pack()

        self.password_entry = ctk.CTkEntry(
            self,
            width=300,
            placeholder_text="Enter your password",
            show="*"
        )
        self.password_entry.pack(pady=10)

        # Login Button
        login_btn = ctk.CTkButton(
            self,
            text="Login",
            command=self.open_dashboard
        )
        login_btn.pack(pady=20)

        # Back Button
        back_btn = ctk.CTkButton(
            self,
            text="Back",
            fg_color="gray",
            command=self.destroy
        )
        back_btn.pack()

    def open_dashboard(self):
        self.destroy()
        DashboardWindow(self.master)