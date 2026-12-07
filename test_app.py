from app import app

def test_health():
    client = app.test_client()
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "healthy"

def test_create_valid_order():
    client = app.test_client()
    res = client.post("/orders", json={"item": "Laptop", "price": 500})
    assert res.status_code == 201
    assert res.get_json()["item"] == "Laptop"

def test_reject_invalid_order():
    client = app.test_client()
    res = client.post("/orders", json={"item": "Book", "price": -10})
    assert res.status_code == 400