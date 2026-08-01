import customtkinter as ctk
from tkinter import messagebox


class MedicineWindow(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)

        self.title("MediATM - Medicine Request")
        self.geometry("700x700")
        self.resizable(False, False)

        # Title
        title = ctk.CTkLabel(
            self,
            text="💊 Medicine Request",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=(20, 10))

        subtitle = ctk.CTkLabel(
            self,
            text="Fill in the details below to request medicine",
            font=("Arial", 14)
        )
        subtitle.pack(pady=(0, 20))

        # Form Frame
        form_frame = ctk.CTkFrame(self)
        form_frame.pack(padx=20, pady=10, fill="both", expand=True)

        # Medicine Name
        ctk.CTkLabel(
            form_frame,
            text="Medicine Name",
            font=("Arial", 16)
        ).pack(pady=(20, 5))

        self.medicine_entry = ctk.CTkEntry(
            form_frame,
            width=350,
            placeholder_text="Enter medicine name"
        )
        self.medicine_entry.pack()

        # Quantity
        ctk.CTkLabel(
            form_frame,
            text="Quantity",
            font=("Arial", 16)
        ).pack(pady=(15, 5))

        self.quantity_entry = ctk.CTkEntry(
            form_frame,
            width=350,
            placeholder_text="Enter quantity"
        )
        self.quantity_entry.pack()

        # Reason
        ctk.CTkLabel(
            form_frame,
            text="Reason",
            font=("Arial", 16)
        ).pack(pady=(15, 5))

        self.reason_text = ctk.CTkTextbox(
            form_frame,
            width=350,
            height=100
        )
        self.reason_text.pack()

        # Priority
        ctk.CTkLabel(
            form_frame,
            text="Priority",
            font=("Arial", 16)
        ).pack(pady=(15, 5))

        self.priority = ctk.StringVar(value="Normal")

        normal = ctk.CTkRadioButton(
            form_frame,
            text="Normal",
            variable=self.priority,
            value="Normal"
        )
        normal.pack()

        urgent = ctk.CTkRadioButton(
            form_frame,
            text="Urgent",
            variable=self.priority,
            value="Urgent"
        )
        urgent.pack()

        # Buttons
        button_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        button_frame.pack(pady=25)

        submit_btn = ctk.CTkButton(
            button_frame,
            text="Submit Request",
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
        medicine = self.medicine_entry.get().strip()
        quantity = self.quantity_entry.get().strip()
        reason = self.reason_text.get("1.0", "end").strip()

        if not medicine or not quantity or not reason:
            messagebox.showwarning(
                "Missing Information",
                "Please fill in all fields."
            )
            return

        # Future Backend Integration:
        # medicine_service.create_request(
        #     medicine,
        #     quantity,
        #     reason,
        #     self.priority.get()
        # )

        messagebox.showinfo(
            "Success",
            "Medicine request submitted successfully!"
        )

        self.clear_fields()

    def clear_fields(self):
        self.medicine_entry.delete(0, "end")
        self.quantity_entry.delete(0, "end")
        self.reason_text.delete("1.0", "end")
        self.priority.set("Normal")