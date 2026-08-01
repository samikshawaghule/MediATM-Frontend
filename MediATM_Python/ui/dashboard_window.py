import customtkinter as ctk

from ui.profile_window import ProfileWindow
from ui.medicine_window import MedicineWindow
from ui.ambulance_window import AmbulanceWindow
from ui.history_window import HistoryWindow
from ui.settings_window import SettingsWindow
from ui.admin_dashboard import AdminDashboard
from ui.atm_locator_window import ATMLocatorWindow
from ui.analytics_window import AnalyticsWindow

from ui.components.primary_button import PrimaryButton
from ui.components.dashboard_card import DashboardCard


class DashboardWindow(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)

        self.title("MediATM - User Dashboard")
        self.geometry("1200x850")
        self.resizable(True, True)

        # ================= Header =================

        header = ctk.CTkLabel(
            self,
            text="🩺 MediATM User Dashboard",
            font=("Arial", 28, "bold")
        )
        header.pack(pady=(10, 5))

        welcome = ctk.CTkLabel(
            self,
            text="Welcome, Samiksha",
            font=("Arial", 18)
        )
        welcome.pack(pady=(0, 10))

        # ================= Dashboard Cards =================

        cards_frame = ctk.CTkFrame(self)
        cards_frame.pack(pady=10)

        DashboardCard(cards_frame, "💊 Medicine Requests", "0").grid(
            row=0, column=0, padx=15, pady=15
        )

        DashboardCard(cards_frame, "🚑 Ambulance Requests", "0").grid(
            row=0, column=1, padx=15, pady=15
        )

        DashboardCard(cards_frame, "🏥 ATM Usage", "0").grid(
            row=1, column=0, padx=15, pady=15
        )

        DashboardCard(cards_frame, "📋 Recent Activity", "No Activity").grid(
            row=1, column=1, padx=15, pady=15
        )

        # ================= Quick Actions =================

        actions = ctk.CTkLabel(
            self,
            text="Quick Actions",
            font=("Arial", 20, "bold")
        )
        actions.pack(pady=(10, 5))

        buttons_frame = ctk.CTkFrame(self)
        buttons_frame.pack(pady=5)

        # Row 1
        PrimaryButton(
            buttons_frame,
            text="💊 Request Medicine",
            command=self.open_medicine
        ).grid(row=0, column=0, padx=8, pady=8)

        PrimaryButton(
            buttons_frame,
            text="🚑 Request Ambulance",
            command=self.open_ambulance
        ).grid(row=0, column=1, padx=8, pady=8)

        PrimaryButton(
            buttons_frame,
            text="👤 View Profile",
            command=self.open_profile
        ).grid(row=0, column=2, padx=8, pady=8)

        # Row 2
        PrimaryButton(
            buttons_frame,
            text="📜 History",
            command=self.open_history
        ).grid(row=1, column=0, padx=8, pady=8)

        PrimaryButton(
            buttons_frame,
            text="⚙️ Settings",
            command=self.open_settings
        ).grid(row=1, column=1, padx=8, pady=8)

        PrimaryButton(
            buttons_frame,
            text="👨‍💼 Admin Dashboard",
            command=self.open_admin
        ).grid(row=1, column=2, padx=8, pady=8)

        # Row 3
        PrimaryButton(
            buttons_frame,
            text="🏥 Medical ATM Locator",
            command=self.open_atm_locator
        ).grid(row=2, column=1, padx=8, pady=8)

        PrimaryButton(
            buttons_frame,
            text="📊 Analytics",
            command=self.open_analytics
        ).grid(row=3, column=1, padx=8, pady=8)

        # ================= Logout =================

        logout_btn = ctk.CTkButton(
            self,
            text="Logout",
            width=220,
            fg_color="red",
            hover_color="darkred",
            command=self.destroy
        )
        logout_btn.pack(pady=10)

    # ================= Functions =================

    def open_profile(self):
        ProfileWindow(self)

    def open_medicine(self):
        MedicineWindow(self)

    def open_ambulance(self):
        AmbulanceWindow(self)

    def open_history(self):
        HistoryWindow(self)

    def open_settings(self):
        SettingsWindow(self)

    def open_admin(self):
        AdminDashboard(self)

    def open_atm_locator(self):
        ATMLocatorWindow(self)

    def open_analytics(self):
        AnalyticsWindow(self)    