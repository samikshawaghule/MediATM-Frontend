import customtkinter as ctk
from ui.login_window import LoginWindow
from ui.register_window import RegisterWindow
from ui.components.primary_button import PrimaryButton

class MainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Theme
        ctk.set_appearance_mode("Light")
        ctk.set_default_color_theme("blue")

        # Window Settings
        self.title("MediATM")
        self.geometry("900x600")
        self.resizable(False, False)

        # Title
        title = ctk.CTkLabel(
            self,
            text="🩺 MediATM",
            font=("Arial", 32, "bold")
        )
        title.pack(pady=(60, 10))

        # Subtitle
        subtitle = ctk.CTkLabel(
            self,
            text="Emergency Medical ATM System",
            font=("Arial", 18)
        )
        subtitle.pack(pady=10)

        # Tagline
        tagline = ctk.CTkLabel(
            self,
            text="Healthcare at Your Fingertips",
            font=("Arial", 14)
        )
        tagline.pack(pady=(0, 40))

        # Login Button
        login_btn = PrimaryButton(
           self,
           text="Login",
            command=self.open_login
        )
        login_btn.pack(pady=10)
        
        # Register Button
        register_btn = PrimaryButton(
             self,
             text="Register",
             command=self.open_register
        )
        register_btn.pack(pady=10)
        
        # Footer
        footer = ctk.CTkLabel(
            self,
            text="Version 1.0",
            font=("Arial", 12)
        )
        footer.pack(side="bottom", pady=20)

    def open_login(self):
        LoginWindow(self)
    def open_register(self):
        RegisterWindow(self)   