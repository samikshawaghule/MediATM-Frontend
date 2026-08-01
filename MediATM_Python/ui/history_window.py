import customtkinter as ctk


class HistoryWindow(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)

        self.title("MediATM - Request History")
        self.geometry("900x700")
        self.resizable(False, False)

        # Title
        title = ctk.CTkLabel(
            self,
            text="📜 Request History",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=20)

        # History Frame
        history_frame = ctk.CTkFrame(self)
        history_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # Table Header
        header = ctk.CTkLabel(
            history_frame,
            text="Request Type        Status        Date",
            font=("Arial", 18, "bold")
        )
        header.pack(pady=(15, 10))

        # Sample Records
        records = [
            "💊 Medicine Request     Completed     30-07-2026",
            "🚑 Ambulance Request    Pending       31-07-2026",
            "💊 Medicine Request     Approved      01-08-2026"
        ]

        for record in records:
            row = ctk.CTkLabel(
                history_frame,
                text=record,
                font=("Arial", 16),
                anchor="w"
            )
            row.pack(fill="x", padx=20, pady=5)

        # Close Button
        close_btn = ctk.CTkButton(
            self,
            text="Back",
            width=200,
            command=self.destroy
        )
        close_btn.pack(pady=20)