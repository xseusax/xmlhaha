from db import session
from models import Order

def process_payment(order_id, amount):
    order = session.query(Order).filter_by(id=order_id).first()

    if not order:
        return {"error": "Order not found"}

    if amount < order.total:
        return {"error": "Insufficient payment"}

    return {
        "message": "Payment successful",
        "total": order.total,
        "paid": amount,
        "change": amount - order.total
    }