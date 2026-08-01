import customtkinter as ctk


class ProfileWindow(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)

        self.title("MediATM - User Profile")
        self.geometry("700x600")
        self.resizable(False, False)

        # Header
        header = ctk.CTkLabel(
            self,
            text="👤 User Profile",
            font=("Arial", 28, "bold")
        )
        header.pack(pady=20)

        # Profile Information
        info_frame = ctk.CTkFrame(self, width=500, height=350)
        info_frame.pack(pady=20)
        info_frame.pack_propagate(False)

        ctk.CTkLabel(
            info_frame,
            text="Name : Samiksha",
            font=("Arial", 18)
        ).pack(pady=10)

        ctk.CTkLabel(
            info_frame,
            text="Email : samiksha@email.com",
            font=("Arial", 18)
        ).pack(pady=10)

        ctk.CTkLabel(
            info_frame,
            text="Phone : +91 9876543210",
            font=("Arial", 18)
        ).pack(pady=10)

        ctk.CTkLabel(
            info_frame,
            text="Blood Group : O+",
            font=("Arial", 18)
        ).pack(pady=10)

        ctk.CTkLabel(
            info_frame,
            text="Address : Pune, Maharashtra",
            font=("Arial", 18)
        ).pack(pady=10)

        # Close Button
        close_btn = ctk.CTkButton(
            self,
            text="Close",
            width=200,
            command=self.destroy
        )
        close_btn.pack(pady=20)