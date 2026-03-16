import customtkinter as ctk
from tkinter import messagebox
from app.models import BillItem
from app.services import price_service, billing_service, excel_service


class BillingPage(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        self.items_in_bill = []
        self.selected_price_items = []
        self.build_ui()
        self.load_categories()

    def build_ui(self):
        self.grid_columnconfigure(0, weight=1)

        title = ctk.CTkLabel(self, text="Clinic Billing", font=ctk.CTkFont(size=24, weight="bold"))
        title.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="w")

        form = ctk.CTkFrame(self)
        form.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        for i in range(4):
            form.grid_columnconfigure(i, weight=1)

        ctk.CTkLabel(form, text="Session").grid(row=0, column=0, padx=10, pady=8, sticky="w")
        self.session_var = ctk.StringVar(value="Morning")
        self.session_menu = ctk.CTkOptionMenu(form, variable=self.session_var, values=["Morning", "Evening"])
        self.session_menu.grid(row=1, column=0, padx=10, pady=8, sticky="ew")

        ctk.CTkLabel(form, text="Patient Name").grid(row=0, column=1, padx=10, pady=8, sticky="w")
        self.patient_entry = ctk.CTkEntry(form)
        self.patient_entry.grid(row=1, column=1, padx=10, pady=8, sticky="ew")

        ctk.CTkLabel(form, text="Phone").grid(row=0, column=2, padx=10, pady=8, sticky="w")
        self.phone_entry = ctk.CTkEntry(form)
        self.phone_entry.grid(row=1, column=2, padx=10, pady=8, sticky="ew")

        ctk.CTkLabel(form, text="Remark").grid(row=0, column=3, padx=10, pady=8, sticky="w")
        self.remark_entry = ctk.CTkEntry(form)
        self.remark_entry.grid(row=1, column=3, padx=10, pady=8, sticky="ew")

        item_frame = ctk.CTkFrame(self)
        item_frame.grid(row=2, column=0, padx=20, pady=10, sticky="ew")
        for i in range(6):
            item_frame.grid_columnconfigure(i, weight=1)

        ctk.CTkLabel(item_frame, text="Category").grid(row=0, column=0, padx=10, pady=8, sticky="w")
        self.category_var = ctk.StringVar(value="")
        self.category_menu = ctk.CTkOptionMenu(
            item_frame, variable=self.category_var, values=[""], command=self.on_category_change
        )
        self.category_menu.grid(row=1, column=0, padx=10, pady=8, sticky="ew")

        ctk.CTkLabel(item_frame, text="Search").grid(row=0, column=1, padx=10, pady=8, sticky="w")
        self.search_entry = ctk.CTkEntry(item_frame)
        self.search_entry.grid(row=1, column=1, padx=10, pady=8, sticky="ew")
        self.search_entry.bind("<KeyRelease>", self.on_search_change)

        ctk.CTkLabel(item_frame, text="Item").grid(row=0, column=2, padx=10, pady=8, sticky="w")
        self.item_var = ctk.StringVar(value="")
        self.item_menu = ctk.CTkOptionMenu(
            item_frame, variable=self.item_var, values=[""], command=self.on_item_change
        )
        self.item_menu.grid(row=1, column=2, padx=10, pady=8, sticky="ew")

        ctk.CTkLabel(item_frame, text="Quantity").grid(row=0, column=3, padx=10, pady=8, sticky="w")
        self.qty_entry = ctk.CTkEntry(item_frame)
        self.qty_entry.grid(row=1, column=3, padx=10, pady=8, sticky="ew")
        self.qty_entry.insert(0, "1")
        self.qty_entry.bind("<KeyRelease>", self.update_subtotal)

        ctk.CTkLabel(item_frame, text="Unit Price").grid(row=0, column=4, padx=10, pady=8, sticky="w")
        self.price_entry = ctk.CTkEntry(item_frame)
        self.price_entry.grid(row=1, column=4, padx=10, pady=8, sticky="ew")
        self.price_entry.bind("<KeyRelease>", self.update_subtotal)

        ctk.CTkLabel(item_frame, text="Subtotal").grid(row=0, column=5, padx=10, pady=8, sticky="w")
        self.subtotal_var = ctk.StringVar(value="0.00")
        self.subtotal_label = ctk.CTkLabel(item_frame, textvariable=self.subtotal_var)
        self.subtotal_label.grid(row=1, column=5, padx=10, pady=8, sticky="w")

        self.add_item_btn = ctk.CTkButton(item_frame, text="Add Item", command=self.add_item)
        self.add_item_btn.grid(row=2, column=0, columnspan=6, padx=10, pady=12, sticky="ew")

        self.items_box = ctk.CTkTextbox(self, height=220)
        self.items_box.grid(row=3, column=0, padx=20, pady=10, sticky="nsew")
        self.grid_rowconfigure(3, weight=1)

        footer = ctk.CTkFrame(self)
        footer.grid(row=4, column=0, padx=20, pady=(10, 20), sticky="ew")
        for i in range(5):
            footer.grid_columnconfigure(i, weight=1)

        ctk.CTkLabel(footer, text="Discount").grid(row=0, column=0, padx=10, pady=8, sticky="w")
        self.discount_entry = ctk.CTkEntry(footer)
        self.discount_entry.grid(row=1, column=0, padx=10, pady=8, sticky="ew")
        self.discount_entry.insert(0, "0")
        self.discount_entry.bind("<KeyRelease>", lambda e: self.refresh_items_box())

        self.total_var = ctk.StringVar(value="0.00")
        self.final_total_var = ctk.StringVar(value="0.00")

        ctk.CTkLabel(footer, text="Total").grid(row=0, column=1, padx=10, pady=8, sticky="w")
        ctk.CTkLabel(footer, textvariable=self.total_var).grid(row=1, column=1, padx=10, pady=8, sticky="w")

        ctk.CTkLabel(footer, text="Final Total").grid(row=0, column=2, padx=10, pady=8, sticky="w")
        ctk.CTkLabel(footer, textvariable=self.final_total_var).grid(row=1, column=2, padx=10, pady=8, sticky="w")

        ctk.CTkButton(footer, text="Save Bill", command=self.save_bill).grid(
            row=1, column=3, padx=10, pady=8, sticky="ew"
        )
        ctk.CTkButton(footer, text="Clear", fg_color="gray40", command=self.clear_form).grid(
            row=1, column=4, padx=10, pady=8, sticky="ew"
        )

    def load_categories(self):
        categories = price_service.get_active_categories()
        if not categories:
            return
        self.category_menu.configure(values=categories)
        self.category_var.set(categories[0])
        self.load_items_for_category(categories[0], "")

    def on_category_change(self, category):
        self.load_items_for_category(category, self.search_entry.get())

    def on_search_change(self, event=None):
        category = self.category_var.get()
        self.load_items_for_category(category, self.search_entry.get())

    def load_items_for_category(self, category, keyword):
        self.selected_price_items = price_service.search_items(category, keyword)
        names = [f"{item.item_code} - {item.item_name}" for item in self.selected_price_items]
        if not names:
            names = [""]
        self.item_menu.configure(values=names)
        self.item_var.set(names[0])
        self.on_item_change(names[0])

    def on_item_change(self, selected):
        if not selected:
            self.price_entry.delete(0, "end")
            self.subtotal_var.set("0.00")
            return

        for item in self.selected_price_items:
            label = f"{item.item_code} - {item.item_name}"
            if label == selected:
                self.price_entry.delete(0, "end")
                self.price_entry.insert(0, str(item.default_price))
                self.update_subtotal()
                break

    def update_subtotal(self, event=None):
        try:
            qty = float(self.qty_entry.get())
            price = float(self.price_entry.get())
            subtotal = billing_service.calculate_subtotal(qty, price)
            self.subtotal_var.set(f"{subtotal:.2f}")
        except ValueError:
            self.subtotal_var.set("0.00")

    def add_item(self):
        selected = self.item_var.get()
        if not selected:
            messagebox.showerror("Error", "Please select an item.")
            return

        try:
            qty = float(self.qty_entry.get())
            unit_price = float(self.price_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Quantity and price must be numbers.")
            return

        chosen = None
        for item in self.selected_price_items:
            if f"{item.item_code} - {item.item_name}" == selected:
                chosen = item
                break

        if chosen is None:
            messagebox.showerror("Error", "Invalid item selected.")
            return

        subtotal = billing_service.calculate_subtotal(qty, unit_price)
        bill_item = BillItem(
            item_code=chosen.item_code,
            item_name=chosen.item_name,
            category=chosen.category,
            quantity=qty,
            unit_price=unit_price,
            subtotal=subtotal,
        )
        self.items_in_bill.append(bill_item)
        self.refresh_items_box()
        self.qty_entry.delete(0, "end")
        self.qty_entry.insert(0, "1")
        self.update_subtotal()

    def refresh_items_box(self):
        self.items_box.delete("1.0", "end")
        for idx, item in enumerate(self.items_in_bill, start=1):
            line = (
                f"{idx}. {item.item_name} | {item.category} | "
                f"Qty: {item.quantity} | Price: {item.unit_price:.2f} | Subtotal: {item.subtotal:.2f}\n"
            )
            self.items_box.insert("end", line)

        total = billing_service.calculate_total(self.items_in_bill)
        try:
            discount = float(self.discount_entry.get())
        except ValueError:
            discount = 0.0

        final_total = billing_service.calculate_final_total(total, discount)
        self.total_var.set(f"{total:.2f}")
        self.final_total_var.set(f"{final_total:.2f}")

    def save_bill(self):
        patient_name = self.patient_entry.get().strip()
        if not patient_name:
            messagebox.showerror("Error", "Patient name is required.")
            return
        if not self.items_in_bill:
            messagebox.showerror("Error", "Please add at least one item.")
            return

        try:
            discount = float(self.discount_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Discount must be a number.")
            return

        bill = billing_service.build_bill(
            session=self.session_var.get(),
            patient_name=patient_name,
            phone=self.phone_entry.get().strip(),
            remark=self.remark_entry.get().strip(),
            discount=discount,
            items=self.items_in_bill,
        )
        file_path = excel_service.save_bill(bill)
        messagebox.showinfo("Saved", f"Bill saved successfully.\nFile: {file_path.name}")
        self.clear_form()

    def clear_form(self):
        self.patient_entry.delete(0, "end")
        self.phone_entry.delete(0, "end")
        self.remark_entry.delete(0, "end")
        self.discount_entry.delete(0, "end")
        self.discount_entry.insert(0, "0")
        self.items_in_bill.clear()
        self.refresh_items_box()