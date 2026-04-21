from db import session
from models import Product

def get_products():
    try:
        products = session.query(Product).all()

        return [
            {
                "id": p.id,
                "name": p.name,
                "price": p.price,
                "stock": p.stock   # ✅ FIXED
            }
            for p in products
        ]

    except Exception as e:
        session.rollback()
        print("DB ERROR:", e)
        return []