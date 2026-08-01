import customtkinter as ctk
from tkinter import messagebox


class AmbulanceWindow(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)

        self.title("MediATM - Ambulance Request")
        self.geometry("700x700")
        self.resizable(False, False)

        # Title
        title = ctk.CTkLabel(
            self,
            text="🚑 Ambulance Request",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=(20, 10))

        subtitle = ctk.CTkLabel(
            self,
            text="Fill in the details below to request an ambulance",
            font=("Arial", 14)
        )
        subtitle.pack(pady=(0, 20))

        # Form Frame
        form_frame = ctk.CTkFrame(self)
        form_frame.pack(padx=20, pady=10, fill="both", expand=True)

        # Patient Name
        ctk.CTkLabel(
            form_frame,
            text="Patient Name",
            font=("Arial", 16)
        ).pack(pady=(20, 5))

        self.name_entry = ctk.CTkEntry(
            form_frame,
            width=350,
            placeholder_text="Enter patient name"
        )
        self.name_entry.pack()

        # Contact Number
        ctk.CTkLabel(
            form_frame,
            text="Contact Number",
            font=("Arial", 16)
        ).pack(pady=(15, 5))

        self.phone_entry = ctk.CTkEntry(
            form_frame,
            width=350,
            placeholder_text="Enter contact number"
        )
        self.phone_entry.pack()

        # Pickup Location
        ctk.CTkLabel(
            form_frame,
            text="Pickup Location",
            font=("Arial", 16)
        ).pack(pady=(15, 5))

        self.location_entry = ctk.CTkEntry(
            form_frame,
            width=350,
            placeholder_text="Enter pickup location"
        )
        self.location_entry.pack()

        # Emergency Details
        ctk.CTkLabel(
            form_frame,
            text="Emergency Details",
            font=("Arial", 16)
        ).pack(pady=(15, 5))

        self.details_text = ctk.CTkTextbox(
            form_frame,
            width=350,
            height=100
        )
        self.details_text.pack()

        # Buttons
        button_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        button_frame.pack(pady=25)

        submit_btn = ctk.CTkButton(
            button_frame,
            text="Request Ambulance",
            width=170,
            command=self.submit_request
        )
        submit_btn.grid(row=0, column=0, padx=10)

        clear_btn = ctk.CTkButton(
            button_frame,
            text="Clear",
            width=170,
            fg_color="orange",
            command=self.clear_fields
        )
        clear_btn.grid(row=0, column=1, padx=10)

        back_btn = ctk.CTkButton(
            self,
            text="Back",
            width=200,
            fg_color="gray",
            command=self.destroy
        )
        back_btn.pack(pady=20)

    def submit_request(self):
        if (
            not self.name_entry.get().strip()
            or not self.phone_entry.get().strip()
            or not self.location_entry.get().strip()
            or not self.details_text.get("1.0", "end").strip()
        ):
            messagebox.showwarning(
                "Missing Information",
                "Please fill in all fields."
            )
            return

        # Future Backend Integration:
        # ambulance_service.create_request(...)

        messagebox.showinfo(
            "Success",
            "Ambulance request submitted successfully!"
        )

        self.clear_fields()

    def clear_fields(self):
        self.name_entry.delete(0, "end")
        self.phone_entry.delete(0, "end")
        self.location_entry.delete(0, "end")
        self.details_text.delete("1.0", "end")