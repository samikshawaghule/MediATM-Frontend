import customtkinter as ctk


class AnalyticsWindow(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)

        self.title("MediATM - Analytics Dashboard")
        self.geometry("1000x650")
        self.resizable(False, False)

        # Title
        title = ctk.CTkLabel(
            self,
            text="📊 Analytics Dashboard",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=20)

        # Statistics Frame
        stats_frame = ctk.CTkFrame(self)
        stats_frame.pack(pady=20)

        self.create_card(stats_frame, "👥 Total Users", "120", 0, 0)
        self.create_card(stats_frame, "💊 Medicine Requests", "56", 0, 1)
        self.create_card(stats_frame, "🚑 Ambulance Requests", "24", 1, 0)
        self.create_card(stats_frame, "🏥 ATM Usage", "89", 1, 1)

        # Recent Report
        report = ctk.CTkFrame(self)
        report.pack(fill="both", expand=True, padx=20, pady=10)

        ctk.CTkLabel(
            report,
            text="Recent Statistics",
            font=("Arial", 20, "bold")
        ).pack(pady=10)

        ctk.CTkLabel(
            report,
            text=(
                "• Total Registered Users : 120\n\n"
                "• Medicine Requests : 56\n\n"
                "• Ambulance Requests : 24\n\n"
                "• Medical ATM Usage : 89\n\n"
                "• System Status : Active ✅"
            ),
            justify="left",
            font=("Arial", 16)
        ).pack(anchor="w", padx=25)

        ctk.CTkButton(
            self,
            text="Close",
            command=self.destroy
        ).pack(pady=15)

    def create_card(self, parent, title, value, row, column):
        card = ctk.CTkFrame(parent, width=250, height=120)
        card.grid(row=row, column=column, padx=20, pady=20)
        card.grid_propagate(False)

        ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 16, "bold")
        ).pack(pady=(20, 5))

        ctk.CTkLabel(
            card,
            text=value,
            font=("Arial", 30, "bold")
        ).pack()