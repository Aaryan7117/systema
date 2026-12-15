from fastapi.testclient import TestClient

from app.main import app
from app.services.billing import reset_store

client = TestClient(app)


def setup_function() -> None:
    reset_store()


def test_health() -> None:
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_create_and_get_order() -> None:
    created = client.post("/api/v1/orders", json={"customer_id": "cust_01", "amount": 100.0})
    assert created.status_code == 201
    oid = created.json()["order_id"]

    fetched = client.get(f"/api/v1/orders/{oid}")
    assert fetched.status_code == 200
    assert fetched.json()["status"] == "paid"


def test_full_refund_integer_amount() -> None:
    created = client.post("/api/v1/orders", json={"customer_id": "cust_02", "amount": 50.0})
    oid = created.json()["order_id"]
    ref = client.post(f"/api/v1/orders/{oid}/refund", json={"amount": 50.0})
    assert ref.status_code == 200
    assert ref.json()["remaining"] == 0.0
