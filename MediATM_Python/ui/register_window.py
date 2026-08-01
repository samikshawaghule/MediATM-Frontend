import customtkinter as ctk


class RegisterWindow(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)

        self.title("MediATM - Register")
        self.geometry("500x650")
        self.resizable(False, False)

        # Title
        title = ctk.CTkLabel(
            self,
            text="🩺 MediATM Register",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=(20, 20))

        # Full Name
        ctk.CTkLabel(self, text="Full Name").pack()
        self.name_entry = ctk.CTkEntry(self, width=320, placeholder_text="Enter your full name")
        self.name_entry.pack(pady=8)

        # Email
        ctk.CTkLabel(self, text="Email").pack()
        self.email_entry = ctk.CTkEntry(self, width=320, placeholder_text="Enter your email")
        self.email_entry.pack(pady=8)

        # Mobile Number
        ctk.CTkLabel(self, text="Mobile Number").pack()
        self.mobile_entry = ctk.CTkEntry(self, width=320, placeholder_text="Enter your mobile number")
        self.mobile_entry.pack(pady=8)

        # Password
        ctk.CTkLabel(self, text="Password").pack()
        self.password_entry = ctk.CTkEntry(
            self,
            width=320,
            placeholder_text="Enter your password",
            show="*"
        )
        self.password_entry.pack(pady=8)

        # Confirm Password
        ctk.CTkLabel(self, text="Confirm Password").pack()
        self.confirm_password_entry = ctk.CTkEntry(
            self,
            width=320,
            placeholder_text="Confirm your password",
            show="*"
        )
        self.confirm_password_entry.pack(pady=15)

        # Register Button
        register_btn = ctk.CTkButton(
            self,
            text="Register"
        )
        register_btn.pack(pady=10)

        # Back Button
        back_btn = ctk.CTkButton(
            self,
            text="Back",
            fg_color="gray",
            command=self.destroy
        )
        back_btn.pack()