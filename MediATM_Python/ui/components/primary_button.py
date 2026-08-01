import customtkinter as ctk


class PrimaryButton(ctk.CTkButton):
    def __init__(self, master, text, command=None):
        super().__init__(
            master=master,
            text=text,
            command=command,
            width=220,
            height=45,
            corner_radius=10,
            font=("Arial", 16, "bold")
        )