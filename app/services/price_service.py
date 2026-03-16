from openpyxl import Workbook, load_workbook
from app.config import PRICE_FILE
from app.models import PriceItem

HEADERS = ["Item Code", "Item Name", "Category", "Default Price", "Active"]
DEFAULT_ITEMS = [
    ["S001", "Consultation", "Service", 5000, "Yes"],
    ["I001", "Injection", "Injection", 3000, "Yes"],
    ["M001", "Paracetamol", "Medicine", 500, "Yes"],
    ["M002", "Amoxicillin", "Medicine", 1200, "Yes"],
]


def ensure_price_file() -> None:
    if PRICE_FILE.exists():
        return

    wb = Workbook()
    ws = wb.active
    ws.title = "Prices"
    ws.append(HEADERS)
    for row in DEFAULT_ITEMS:
        ws.append(row)
    wb.save(PRICE_FILE)


def load_prices() -> list[PriceItem]:
    ensure_price_file()
    wb = load_workbook(PRICE_FILE)
    ws = wb["Prices"]
    items: list[PriceItem] = []

    for row in ws.iter_rows(min_row=2, values_only=True):
        if not row or not row[0]:
            continue
        items.append(
            PriceItem(
                item_code=str(row[0]),
                item_name=str(row[1]),
                category=str(row[2]),
                default_price=float(row[3]),
                active=str(row[4]),
            )
        )
    return items


def get_active_categories() -> list[str]:
    items = load_prices()
    categories = sorted({item.category for item in items if item.active.lower() == "yes"})
    return categories


def get_active_items_by_category(category: str) -> list[PriceItem]:
    items = load_prices()
    return [item for item in items if item.active.lower() == "yes" and item.category == category]


def search_items(category: str, keyword: str) -> list[PriceItem]:
    keyword = keyword.lower().strip()
    items = get_active_items_by_category(category)
    if not keyword:
        return items
    return [item for item in items if keyword in item.item_name.lower() or keyword in item.item_code.lower()]


def update_price(item_code: str, new_price: float) -> None:
    ensure_price_file()
    wb = load_workbook(PRICE_FILE)
    ws = wb["Prices"]

    for row in ws.iter_rows(min_row=2):
        if str(row[0].value) == item_code:
            row[3].value = float(new_price)
            break

    wb.save(PRICE_FILE)