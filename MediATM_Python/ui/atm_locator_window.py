import customtkinter as ctk


class ATMLocatorWindow(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)

        self.title("Medical ATM Locator")
        self.geometry("900x600")

        title = ctk.CTkLabel(
            self,
            text="🏥 Nearby Medical ATMs",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=20)

        frame = ctk.CTkFrame(self)
        frame.pack(padx=20, pady=20, fill="both", expand=True)

        data = [
            ("Medical ATM - Pune Station", "2.1 km", "Available"),
            ("Medical ATM - Shivajinagar", "3.4 km", "Available"),
            ("Medical ATM - Hinjewadi", "5.8 km", "Busy"),
            ("Medical ATM - Kothrud", "7.0 km", "Available"),
        ]

        for i, (name, distance, status) in enumerate(data):
            ctk.CTkLabel(frame, text=name, font=("Arial", 16, "bold")).grid(row=i, column=0, padx=20, pady=15, sticky="w")
            ctk.CTkLabel(frame, text=distance, font=("Arial", 15)).grid(row=i, column=1, padx=20)
            ctk.CTkLabel(frame, text=status, font=("Arial", 15)).grid(row=i, column=2, padx=20)

        ctk.CTkButton(
            self,
            text="Close",
            command=self.destroy
        ).pack(pady=20)