from pathlib import Path
from openpyxl import Workbook, load_workbook
from app.config import DAILY_DIR
from app.models import Bill

BILLS_HEADERS = [
    "Bill No", "Date", "Session", "Patient Name", "Phone", "Total", "Discount", "Final Total", "Remark"
]
ITEMS_HEADERS = [
    "Bill No", "Item Code", "Item Name", "Category", "Quantity", "Unit Price", "Subtotal"
]


def get_daily_file(date_str: str) -> Path:
    return DAILY_DIR / f"{date_str}.xlsx"


def ensure_daily_file(date_str: str) -> Path:
    file_path = get_daily_file(date_str)
    if file_path.exists():
        return file_path

    wb = Workbook()
    ws1 = wb.active
    ws1.title = "Bills"
    ws1.append(BILLS_HEADERS)

    ws2 = wb.create_sheet("Items")
    ws2.append(ITEMS_HEADERS)

    wb.save(file_path)
    return file_path


def save_bill(bill: Bill) -> Path:
    file_path = ensure_daily_file(bill.date_str)
    wb = load_workbook(file_path)

    bills_ws = wb["Bills"]
    items_ws = wb["Items"]

    bills_ws.append([
        bill.bill_no,
        bill.date_str,
        bill.session,
        bill.patient_name,
        bill.phone,
        bill.total,
        bill.discount,
        bill.final_total,
        bill.remark,
    ])

    for item in bill.items:
        items_ws.append([
            bill.bill_no,
            item.item_code,
            item.item_name,
            item.category,
            item.quantity,
            item.unit_price,
            item.subtotal,
        ])

    wb.save(file_path)
    return file_path