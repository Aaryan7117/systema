from fastapi.testclient import TestClient

from app.main import app
from app.services.ledger import reset_ledger

client = TestClient(app)


def setup_function() -> None:
    reset_ledger()


def test_health() -> None:
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_create_and_settle_invoice() -> None:
    created = client.post("/api/v1/invoices", json={"account_id": "acc_01", "subtotal": 200.0})
    assert created.status_code == 201
    iid = created.json()["invoice_id"]

    res = client.post(f"/api/v1/invoices/{iid}/apply-credit", json={"amount": 200.0})
    assert res.status_code == 200
    assert res.json()["remaining_balance"] == 0.0
    assert client.get(f"/api/v1/invoices/{iid}").json()["status"] == "settled"
