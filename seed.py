from db import SessionLocal
from models import Product, init_db


def seed_products(target_session=None):
    session = target_session or SessionLocal()

    try:
        count = session.query(Product).count()

        if count == 0:
            products = [
                Product(name="Laptop", price=50000, stock=10),
                Product(name="Mouse", price=500, stock=50),
                Product(name="Keyboard", price=1200, stock=30),
                Product(name="Headset", price=1500, stock=20),
                Product(name="Monitor", price=8000, stock=15),
            ]

            session.add_all(products)
            session.commit()
            print("Seeded default products.")
        else:
            print("Products already exist in database.")
    finally:
        if target_session is None:
            session.close()


def bootstrap_database():
    init_db()
    seed_products()
