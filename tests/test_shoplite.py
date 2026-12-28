
import pytest
from fastapi.testclient import TestClient

from demo_app import main as shoplite


client = TestClient(shoplite.app)


@pytest.fixture(autouse=True)
def reset_orders():
    shoplite.orders.clear()
    shoplite.next_order_id = 1


def sample_order():
    return {
        "customer_name": "Chirag",
        "item_name": "Laptop",
        "quantity": 2,
        "unit_price": 50000
    }


# 1. Order successfully create
def test_create_order():
    response = client.post("/orders", json=sample_order())

    assert response.status_code == 201
    assert response.json()["order_id"] == 1


# 2. Total amount correctly calculate
def test_order_total_amount():
    response = client.post("/orders", json=sample_order())

    assert float(response.json()["total_amount"]) == 100000


# 3. Order successfully retrieve
def test_get_order():
    created = client.post("/orders", json=sample_order())
    order_id = created.json()["order_id"]

    response = client.get(f"/orders/{order_id}")

    assert response.status_code == 200
    assert response.json()["item_name"] == "Laptop"


# 4. Non-existing order on 404 
def test_get_order_not_found():
    response = client.get("/orders/999")

    assert response.status_code == 404


# 5. Invoice successfully generate
def test_get_invoice():
    created = client.post("/orders", json=sample_order())
    order_id = created.json()["order_id"]

    response = client.get(f"/orders/{order_id}/invoice")

    assert response.status_code == 200
    assert response.json()["invoice_id"] == "INV-0001"


# 6. Invoice mein correct total
def test_invoice_total():
    created = client.post("/orders", json=sample_order())
    order_id = created.json()["order_id"]

    response = client.get(f"/orders/{order_id}/invoice")

    assert float(response.json()["total_amount"]) == 100000


# 7. Non-existing order invoice 
def test_invoice_not_found():
    response = client.get("/orders/999/invoice")

    assert response.status_code == 404


# 8. Zero quantity reject
def test_create_order_zero_quantity():
    data = sample_order()
    data["quantity"] = 0

    response = client.post("/orders", json=data)

    assert response.status_code == 422


# 9. Negative price reject
def test_create_order_negative_price():
    data = sample_order()
    data["unit_price"] = -100

    response = client.post("/orders", json=data)

    assert response.status_code == 422


# 10. Invalid customer name reject
def test_create_order_invalid_customer():
    data = sample_order()
    data["customer_name"] = "A"

    response = client.post("/orders", json=data)

    assert response.status_code == 422
