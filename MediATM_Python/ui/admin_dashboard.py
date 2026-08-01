import customtkinter as ctk


class AdminDashboard(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)

        self.title("MediATM - Admin Dashboard")
        self.geometry("1100x750")
        self.resizable(False, False)

        # ================= Header =================

        title = ctk.CTkLabel(
            self,
            text="👨‍💼 Admin Dashboard",
            font=("Arial", 30, "bold")
        )
        title.pack(pady=(20, 5))

        subtitle = ctk.CTkLabel(
            self,
            text="System Overview",
            font=("Arial", 18)
        )
        subtitle.pack(pady=(0, 20))

        # ================= Statistics =================

        stats_frame = ctk.CTkFrame(self)
        stats_frame.pack(pady=10)

        self.create_card(stats_frame, "👥 Total Users", "125", 0, 0)
        self.create_card(stats_frame, "💊 Medicine Requests", "54", 0, 1)
        self.create_card(stats_frame, "🚑 Ambulance Requests", "18", 1, 0)
        self.create_card(stats_frame, "🏥 ATM Usage Today", "39", 1, 1)

        # ================= Quick Actions =================

        actions = ctk.CTkLabel(
            self,
            text="Quick Actions",
            font=("Arial", 22, "bold")
        )
        actions.pack(pady=(25,10))

        btn_frame = ctk.CTkFrame(self)
        btn_frame.pack()

        ctk.CTkButton(
            btn_frame,
            text="Manage Users",
            width=180
        ).grid(row=0,column=0,padx=10,pady=10)

        ctk.CTkButton(
            btn_frame,
            text="Medicine Requests",
            width=180
        ).grid(row=0,column=1,padx=10,pady=10)

        ctk.CTkButton(
            btn_frame,
            text="Ambulance Requests",
            width=180
        ).grid(row=0,column=2,padx=10,pady=10)

        ctk.CTkButton(
            btn_frame,
            text="Reports",
            width=180
        ).grid(row=1,column=0,padx=10,pady=10)

        ctk.CTkButton(
            btn_frame,
            text="Analytics",
            width=180
        ).grid(row=1,column=1,padx=10,pady=10)

        ctk.CTkButton(
            btn_frame,
            text="Medical ATM Status",
            width=180
        ).grid(row=1,column=2,padx=10,pady=10)

        back = ctk.CTkButton(
            self,
            text="Back",
            width=200,
            fg_color="gray",
            command=self.destroy
        )
        back.pack(pady=25)

    def create_card(self, parent, title, value, row, column):

        frame = ctk.CTkFrame(parent, width=300, height=130)

        frame.grid(row=row,column=column,padx=20,pady=20)

        frame.grid_propagate(False)

        ctk.CTkLabel(
            frame,
            text=title,
            font=("Arial",18,"bold")
        ).pack(pady=(20,5))

        ctk.CTkLabel(
            frame,
            text=value,
            font=("Arial",30,"bold")
        ).pack()