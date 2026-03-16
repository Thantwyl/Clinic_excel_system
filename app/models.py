from dataclasses import dataclass
from typing import List

@dataclass
class PriceItem:
    item_code: str
    item_name: str
    category: str
    default_price: float
    active: str = "Yes"

@dataclass
class BillItem:
    item_code: str
    item_name: str
    category: str
    quantity: float
    unit_price: float
    subtotal: float

@dataclass
class Bill:
    bill_no: str
    date_str: str
    session: str
    patient_name: str
    phone: str
    remark: str
    total: float
    discount: float
    final_total: float
    items: List[BillItem]