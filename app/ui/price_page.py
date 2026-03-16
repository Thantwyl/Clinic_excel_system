import customtkinter as ctk
from tkinter import messagebox
from app.services import price_service

class PricePage(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        self.all_items = []
        self.selected_item_code = None
        self.build_ui()
        self.load_items()

    def build_ui(self):
        self.grid_columnconfigure(0, weight=1)

        title = ctk.CTkLabel(self, text="Price Management", font=ctk.CTkFont(size=24, weight="bold"))
        title.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="w")

        self.list_box = ctk.CTkTextbox(self, height=300)
        self.list_box.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")
        self.grid_rowconfigure(1, weight=1)

        form = ctk.CTkFrame(self)
        form.grid(row=2, column=0, padx=20, pady=(0, 20), sticky="ew")
        for i in range(3):
            form.grid_columnconfigure(i, weight=1)

        ctk.CTkLabel(form, text="Item Code").grid(row=0, column=0, padx=10, pady=8, sticky="w")
        self.code_entry = ctk.CTkEntry(form)
        self.code_entry.grid(row=1, column=0, padx=10, pady=8, sticky="ew")

        ctk.CTkLabel(form, text="New Price").grid(row=0, column=1, padx=10, pady=8, sticky="w")
        self.price_entry = ctk.CTkEntry(form)
        self.price_entry.grid(row=1, column=1, padx=10, pady=8, sticky="ew")

        ctk.CTkButton(form, text="Update Price", command=self.update_price).grid(row=1, column=2, padx=10, pady=8, sticky="ew")

    def load_items(self):
        self.all_items = price_service.load_prices()
        self.list_box.delete("1.0", "end")
        for item in self.all_items:
            line = f"{item.item_code} | {item.item_name} | {item.category} | Price: {item.default_price:.2f} | Active: {item.active}\n"
            self.list_box.insert("end", line)

    def update_price(self):
        item_code = self.code_entry.get().strip()
        if not item_code:
            messagebox.showerror("Error", "Item code is required.")
            return
        try:
            new_price = float(self.price_entry.get())
        except ValueError:
            messagebox.showerror("Error", "New price must be a number.")
            return

        price_service.update_price(item_code, new_price)
        messagebox.showinfo("Success", "Price updated successfully.")
        self.load_items()
        self.code_entry.delete(0, "end")
        self.price_entry.delete(0, "end")