import customtkinter as ctk
from tkinter import messagebox


class SettingsWindow(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)

        self.title("MediATM - Settings")
        self.geometry("650x550")
        self.resizable(False, False)

        title = ctk.CTkLabel(
            self,
            text="⚙️ Settings",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=20)

        frame = ctk.CTkFrame(self)
        frame.pack(padx=20, pady=10, fill="both", expand=True)

        # Theme
        ctk.CTkLabel(
            frame,
            text="Appearance",
            font=("Arial", 16, "bold")
        ).pack(pady=(20,5))

        self.theme = ctk.CTkOptionMenu(
            frame,
            values=["Light", "Dark", "System"],
            command=self.change_theme
        )
        self.theme.set("Light")
        self.theme.pack()

        # Notifications
        self.notification = ctk.CTkCheckBox(
            frame,
            text="Enable Notifications"
        )
        self.notification.pack(pady=20)

        # Auto Logout
        self.auto_logout = ctk.CTkCheckBox(
            frame,
            text="Enable Auto Logout"
        )
        self.auto_logout.pack()

        # Language
        ctk.CTkLabel(
            frame,
            text="Language",
            font=("Arial",16,"bold")
        ).pack(pady=(20,5))

        self.language = ctk.CTkOptionMenu(
            frame,
            values=["English","Hindi","Marathi"]
        )
        self.language.pack()

        # Save Button
        save_btn = ctk.CTkButton(
            frame,
            text="Save Settings",
            width=220,
            command=self.save_settings
        )
        save_btn.pack(pady=30)

        back_btn = ctk.CTkButton(
            self,
            text="Back",
            width=180,
            fg_color="gray",
            command=self.destroy
        )
        back_btn.pack(pady=15)

    def change_theme(self, mode):
        ctk.set_appearance_mode(mode)

    def save_settings(self):
        messagebox.showinfo(
            "Settings",
            "Settings saved successfully!"
        )