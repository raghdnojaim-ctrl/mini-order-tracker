from flask import Flask, jsonify, request

app = Flask(__name__)
orders = []

@app.route("/")
def home():
    return jsonify({
        "app": "Mini Order Tracker",
        "version": "1.1",
        "status": "running"
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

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
        return jsonify(order), 201
    return jsonify(orders), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)