from datetime import datetime
from app.models import BillItem, Bill


def calculate_subtotal(quantity: float, unit_price: float) -> float:
    return round(quantity * unit_price, 2)


def calculate_total(items: list[BillItem]) -> float:
    return round(sum(item.subtotal for item in items), 2)


def calculate_final_total(total: float, discount: float) -> float:
    return round(total - discount, 2)


def generate_bill_no() -> str:
    now = datetime.now()
    return f"BILL-{now.strftime('%Y%m%d-%H%M%S')}"


def build_bill(
    session: str,
    patient_name: str,
    phone: str,
    remark: str,
    discount: float,
    items: list[BillItem],
) -> Bill:
    total = calculate_total(items)
    final_total = calculate_final_total(total, discount)
    return Bill(
        bill_no=generate_bill_no(),
        date_str=datetime.now().strftime("%Y-%m-%d"),
        session=session,
        patient_name=patient_name,
        phone=phone,
        remark=remark,
        total=total,
        discount=discount,
        final_total=final_total,
        items=items,
    )