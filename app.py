from flask import Flask, jsonify, request, render_template
from inventory import get_products
from order import get_orders, create_order
from payment import process_payment
from db import session
from models import init_db
from seed import bootstrap_database

app = Flask(__name__)
bootstrap_database()

# -------------------
# HOME PAGE (UI)
# -------------------
@app.route('/')
def home():
    return render_template('index.html')


# -------------------
# PRODUCTS
# -------------------
@app.route('/products', methods=['GET'])
def products():
    try:
        data = get_products()
        return jsonify(data)
    except Exception as e:
        session.rollback()  # 🔥 FIX: resets broken transaction
        return jsonify({"error": str(e)}), 500


# -------------------
# ORDERS
# -------------------
@app.route('/orders', methods=['GET'])
def orders():
    try:
        data = get_orders()
        return jsonify(data)
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500


# -------------------
# CREATE ORDER
# -------------------
@app.route('/create_order', methods=['POST'])
def new_order():
    try:
        data = request.json

        order_data = create_order(
            data["customer_name"],
            data["items"]
        )

        if not order_data:
            return jsonify({"error": "Invalid order"}), 400

        return jsonify({
            "message": "Order created",
            "order_id": order_data["order_id"],
            "order_total": order_data["order_total"],
            "receipt": order_data["receipt"],
        })

    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500


# -------------------
# PAYMENT
# -------------------
@app.route('/pay', methods=['POST'])
def pay():
    try:
        data = request.json
        result = process_payment(data["order_id"], data["amount"])
        return jsonify(result)

    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500


# -------------------
# RUN SERVER
# -------------------
if __name__ == '__main__':
    init_db()
    app.run(debug=True)
