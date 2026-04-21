from db import session
from models import Product

products = session.query(Product).all()

for p in products:
    print(p.id, p.name, p.price, p.stock)