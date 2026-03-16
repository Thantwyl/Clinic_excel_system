import customtkinter as ctk
from app.ui.billing_page import BillingPage
from app.ui.price_page import PricePage
from app.services.price_service import ensure_price_file


class MainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Clinic Billing System")
        self.geometry("1100x700")
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        ensure_price_file()

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        sidebar = ctk.CTkFrame(self, width=220)
        sidebar.grid(row=0, column=0, sticky="nsw")
        sidebar.grid_rowconfigure(10, weight=1)

        ctk.CTkLabel(sidebar, text="Clinic System", font=ctk.CTkFont(size=22, weight="bold")).grid(
            row=0, column=0, padx=20, pady=(20, 20)
        )

        ctk.CTkButton(sidebar, text="Billing", command=lambda: self.show_page("billing")).grid(
            row=1, column=0, padx=20, pady=10, sticky="ew"
        )
        ctk.CTkButton(sidebar, text="Price Management", command=lambda: self.show_page("prices")).grid(
            row=2, column=0, padx=20, pady=10, sticky="ew"
        )

        self.container = ctk.CTkFrame(self)
        self.container.grid(row=0, column=1, sticky="nsew")
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.pages = {
            "billing": BillingPage(self.container),
            "prices": PricePage(self.container),
        }

        for page in self.pages.values():
            page.grid(row=0, column=0, sticky="nsew")

        self.show_page("billing")

    def show_page(self, name: str):
        self.pages[name].tkraise()
        if name == "prices":
            self.pages[name].load_items()