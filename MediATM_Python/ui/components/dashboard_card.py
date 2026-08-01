import customtkinter as ctk


class DashboardCard(ctk.CTkFrame):
    def __init__(self, parent, title, value, color="#1F6AA5"):
        super().__init__(parent)

        self.configure(
            width=220,
            height=120,
            corner_radius=15,
            fg_color=color
        )

        self.pack_propagate(False)

        title_label = ctk.CTkLabel(
            self,
            text=title,
            font=("Arial", 18, "bold"),
            text_color="white"
        )
        title_label.pack(pady=(20, 5))

        value_label = ctk.CTkLabel(
            self,
            text=value,
            font=("Arial", 28, "bold"),
            text_color="white"
        )
        value_label.pack()