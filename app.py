import logging
from flask import Flask, jsonify, request
from werkzeug.exceptions import HTTPException

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

app = Flask(__name__)
orders = []
metrics = {"total_requests": 0, "total_errors": 0}

@app.before_request
def count_requests():
    metrics["total_requests"] += 1

@app.errorhandler(Exception)
def handle_exception(e):
    if isinstance(e, HTTPException):
        return e
    metrics["total_errors"] += 1
    app.logger.error(f"CRASH on {request.path}: {e}", exc_info=True)
    return jsonify({"error": "Internal Server Error"}), 500

@app.route("/")
def home():
    app.logger.info("Home page visited")
    return jsonify({
        "app": "Mini Order Tracker",
        "version": "1.2",
        "status": "running"
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.route("/metrics")
def get_metrics():
    return jsonify(metrics), 200

@app.route("/orders", methods=["GET", "POST"])
def handle_orders():
    if request.method == "POST":
        data = request.get_json() or {}
        item = data.get("item")
        price = data.get("price", 0)
        if not item or price <= 0:
            return jsonify({"error": "Invalid order"}), 400
        order = {"id": len(orders) + 1, "item": item, "price": price}
        orders.append(order)
        app.logger.info(f"New order created: {item}")
        return jsonify(order), 201
    return jsonify(orders), 200

@app.route("/discount")
def apply_discount():
    # عطل برمجي متعمّد (القسمة على صفر) لمحاكاة حادثة بعد النشر
    total = 100
    items_count = 0
    return jsonify({"discount": total / items_count})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)