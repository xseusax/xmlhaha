from db import session
from models import Order, OrderItem, Product, Receipt

def create_order(customer_name, items):
    total = 0
    product_rows = []

    for item in items:
        product = session.query(Product).filter_by(id=item["product_id"]).first()

        if not product or product.stock < item["quantity"]:
            session.rollback()
            return None

        quantity = item["quantity"]
        line_total = product.price * quantity
        total += line_total
        product_rows.append({
            "product": product,
            "quantity": quantity,
            "line_total": line_total,
        })

    try:
        order = Order(customer_name=customer_name, total=total)
        session.add(order)
        session.flush()

        receipts = []

        for row in product_rows:
            product = row["product"]
            quantity = row["quantity"]
            line_total = row["line_total"]

            order_item = OrderItem(
                order_id=order.id,
                product_id=product.id,
                quantity=quantity
            )
            session.add(order_item)

            product.stock -= quantity

            receipt = Receipt(
                order_id=order.id,
                product_id=product.id,
                product_name=product.name,
                quantity=quantity,
                unit_price=product.price,
                total=line_total,
                remaining_stock=product.stock,
                payment_status="Paid",
            )
            session.add(receipt)
            receipts.append(receipt)

        session.commit()

        latest_receipt = receipts[-1]
        return {
            "order_id": order.id,
            "customer_name": order.customer_name,
            "order_total": order.total,
            "receipt": {
                "receipt_id": latest_receipt.id,
                "product_id": latest_receipt.product_id,
                "product_name": latest_receipt.product_name,
                "quantity": latest_receipt.quantity,
                "unit_price": latest_receipt.unit_price,
                "total": latest_receipt.total,
                "remaining_stock": latest_receipt.remaining_stock,
                "payment_status": latest_receipt.payment_status,
                "created_at": latest_receipt.created_at.isoformat() if latest_receipt.created_at else None,
            }
        }
    except Exception:
        session.rollback()
        raise

def get_orders():
    receipts = session.query(Receipt).order_by(Receipt.id.desc()).all()

    return [
        {
            "id": receipt.id,
            "order_id": receipt.order_id,
            "product_id": receipt.product_id,
            "product_name": receipt.product_name,
            "quantity": receipt.quantity,
            "unit_price": receipt.unit_price,
            "total": receipt.total,
            "remaining_stock": receipt.remaining_stock,
            "payment_status": receipt.payment_status,
            "created_at": receipt.created_at.isoformat() if receipt.created_at else None,
        }
        for receipt in receipts
    ]
