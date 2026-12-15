from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

import pytest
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


def test_float_drift_zero_point_three() -> None:
    created = client.post("/api/v1/invoices", json={"account_id": "acc_drift", "subtotal": 0.3})
    assert created.status_code == 201
    iid = created.json()["invoice_id"]

    first = client.post(f"/api/v1/invoices/{iid}/apply-credit", json={"amount": 0.1})
    assert first.status_code == 200
    assert first.json()["remaining_balance"] == 0.2

    second = client.post(f"/api/v1/invoices/{iid}/apply-credit", json={"amount": 0.2})
    assert second.status_code == 200
    assert second.json()["remaining_balance"] == 0.0

    invoice = client.get(f"/api/v1/invoices/{iid}").json()
    assert invoice["status"] == "settled"
    assert invoice["credited_amount"] == 0.3

    over = client.post(f"/api/v1/invoices/{iid}/apply-credit", json={"amount": 0.01})
    assert over.status_code == 400


def test_decimal_precision_nineteen_ninety_nine_and_string() -> None:
    created = client.post("/api/v1/invoices", json={"account_id": "acc_dec", "subtotal": 19.99})
    assert created.status_code == 201
    iid = created.json()["invoice_id"]

    part = client.post(f"/api/v1/invoices/{iid}/apply-credit", json={"amount": 9.99})
    assert part.status_code == 200
    assert part.json()["remaining_balance"] == 10.0

    str_inv = client.post("/api/v1/invoices", json={"account_id": "acc_str", "subtotal": "10.10"})
    assert str_inv.status_code == 201
    str_iid = str_inv.json()["invoice_id"]

    c1 = client.post(f"/api/v1/invoices/{str_iid}/apply-credit", json={"amount": "5.05"})
    assert c1.status_code == 200
    assert c1.json()["remaining_balance"] == 5.05

    c2 = client.post(f"/api/v1/invoices/{str_iid}/apply-credit", json={"amount": "5.05"})
    assert c2.status_code == 200
    assert c2.json()["remaining_balance"] == 0.0
    assert client.get(f"/api/v1/invoices/{str_iid}").json()["status"] == "settled"


@pytest.mark.parametrize("bad_amount", [0, -1, True, "NaN", "Infinity"])
def test_invalid_amounts_rejected_with_422(bad_amount: object) -> None:
    create_resp = client.post(
        "/api/v1/invoices",
        json={"account_id": "acc_bad", "subtotal": bad_amount},
    )
    assert create_resp.status_code == 422

    valid_inv = client.post("/api/v1/invoices", json={"account_id": "acc_ok", "subtotal": 100.0})
    assert valid_inv.status_code == 201
    iid = valid_inv.json()["invoice_id"]

    credit_resp = client.post(
        f"/api/v1/invoices/{iid}/apply-credit",
        json={"amount": bad_amount},
    )
    assert credit_resp.status_code == 422


def test_idempotency_replay_numeric_equivalence_and_post_settlement() -> None:
    created = client.post("/api/v1/invoices", json={"account_id": "acc_idem", "subtotal": 100.0})
    assert created.status_code == 201
    iid = created.json()["invoice_id"]

    first = client.post(
        f"/api/v1/invoices/{iid}/apply-credit",
        headers={"Idempotency-Key": "key-50"},
        json={"amount": 50.0, "note": "partial"},
    )
    assert first.status_code == 200
    assert "X-Idempotent-Replay" not in first.headers
    first_body = first.json()

    replay = client.post(
        f"/api/v1/invoices/{iid}/apply-credit",
        headers={"Idempotency-Key": "key-50"},
        json={"amount": "50.00", "note": "partial"},
    )
    assert replay.status_code == 200
    assert replay.headers.get("X-Idempotent-Replay") == "true"
    assert replay.json() == first_body

    settle = client.post(
        f"/api/v1/invoices/{iid}/apply-credit",
        headers={"Idempotency-Key": "key-settle"},
        json={"amount": 50.0, "note": "final"},
    )
    assert settle.status_code == 200
    assert settle.json()["remaining_balance"] == 0.0
    assert client.get(f"/api/v1/invoices/{iid}").json()["status"] == "settled"

    post_settle_replay = client.post(
        f"/api/v1/invoices/{iid}/apply-credit",
        headers={"Idempotency-Key": "key-settle"},
        json={"amount": "50.00", "note": "final"},
    )
    assert post_settle_replay.status_code == 200
    assert post_settle_replay.headers.get("X-Idempotent-Replay") == "true"
    assert post_settle_replay.json() == settle.json()


def test_idempotency_conflict_returns_409() -> None:
    inv1 = client.post("/api/v1/invoices", json={"account_id": "acc_1", "subtotal": 100.0}).json()[
        "invoice_id"
    ]
    inv2 = client.post("/api/v1/invoices", json={"account_id": "acc_2", "subtotal": 100.0}).json()[
        "invoice_id"
    ]

    ok = client.post(
        f"/api/v1/invoices/{inv1}/apply-credit",
        headers={"Idempotency-Key": "shared-key"},
        json={"amount": 25.0, "note": "initial"},
    )
    assert ok.status_code == 200

    diff_amount = client.post(
        f"/api/v1/invoices/{inv1}/apply-credit",
        headers={"Idempotency-Key": "shared-key"},
        json={"amount": 30.0, "note": "initial"},
    )
    assert diff_amount.status_code == 409

    diff_note = client.post(
        f"/api/v1/invoices/{inv1}/apply-credit",
        headers={"Idempotency-Key": "shared-key"},
        json={"amount": 25.0, "note": "other"},
    )
    assert diff_note.status_code == 409

    diff_invoice = client.post(
        f"/api/v1/invoices/{inv2}/apply-credit",
        headers={"Idempotency-Key": "shared-key"},
        json={"amount": 25.0, "note": "initial"},
    )
    assert diff_invoice.status_code == 409


@pytest.mark.parametrize("blank_key", ["", "   ", "\t\n"])
def test_blank_idempotency_key_returns_422(blank_key: str) -> None:
    iid = client.post("/api/v1/invoices", json={"account_id": "acc_blank", "subtotal": 50.0}).json()[
        "invoice_id"
    ]
    resp = client.post(
        f"/api/v1/invoices/{iid}/apply-credit",
        headers={"Idempotency-Key": blank_key},
        json={"amount": 10.0},
    )
    assert resp.status_code == 422


def test_failed_requests_are_not_cached_for_idempotency() -> None:
    not_found = client.post(
        "/api/v1/invoices/inv_missing/apply-credit",
        headers={"Idempotency-Key": "reuse-after-404"},
        json={"amount": 10.0},
    )
    assert not_found.status_code == 404

    iid = client.post("/api/v1/invoices", json={"account_id": "acc_retry", "subtotal": 50.0}).json()[
        "invoice_id"
    ]
    after_404 = client.post(
        f"/api/v1/invoices/{iid}/apply-credit",
        headers={"Idempotency-Key": "reuse-after-404"},
        json={"amount": 10.0},
    )
    assert after_404.status_code == 200
    assert "X-Idempotent-Replay" not in after_404.headers

    exceeds = client.post(
        f"/api/v1/invoices/{iid}/apply-credit",
        headers={"Idempotency-Key": "reuse-after-400"},
        json={"amount": 99.0},
    )
    assert exceeds.status_code == 400

    after_400 = client.post(
        f"/api/v1/invoices/{iid}/apply-credit",
        headers={"Idempotency-Key": "reuse-after-400"},
        json={"amount": 15.0},
    )
    assert after_400.status_code == 200
    assert "X-Idempotent-Replay" not in after_400.headers


def test_concurrent_same_key_idempotency_replay() -> None:
    iid = client.post("/api/v1/invoices", json={"account_id": "acc_conc1", "subtotal": 100.0}).json()[
        "invoice_id"
    ]
    workers = 8
    barrier = Barrier(workers)

    def send_credit(_: int) -> tuple[int, dict, str | None]:
        barrier.wait(timeout=5)
        with TestClient(app) as local_client:
            resp = local_client.post(
                f"/api/v1/invoices/{iid}/apply-credit",
                headers={"Idempotency-Key": "conc-same-key"},
                json={"amount": 25.0, "note": "concurrent"},
            )
            return resp.status_code, resp.json(), resp.headers.get("X-Idempotent-Replay")

    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(send_credit, range(workers)))

    assert all(status == 200 for status, _, _ in results)
    credit_ids = {body["credit_id"] for _, body, _ in results}
    assert len(credit_ids) == 1
    replays = [hdr for _, _, hdr in results if hdr == "true"]
    non_replays = [hdr for _, _, hdr in results if hdr is None]
    assert len(replays) == workers - 1
    assert len(non_replays) == 1

    invoice = client.get(f"/api/v1/invoices/{iid}").json()
    assert invoice["credited_amount"] == 25.0


def test_concurrent_distinct_keys_prevent_over_credit() -> None:
    iid = client.post("/api/v1/invoices", json={"account_id": "acc_conc2", "subtotal": 100.0}).json()[
        "invoice_id"
    ]
    workers = 8
    barrier = Barrier(workers)

    def send_distinct(idx: int) -> int:
        barrier.wait(timeout=5)
        with TestClient(app) as local_client:
            resp = local_client.post(
                f"/api/v1/invoices/{iid}/apply-credit",
                headers={"Idempotency-Key": f"conc-key-{idx}"},
                json={"amount": 30.0, "note": "race"},
            )
            return resp.status_code

    with ThreadPoolExecutor(max_workers=workers) as pool:
        statuses = list(pool.map(send_distinct, range(workers)))

    assert statuses.count(200) == 3
    assert statuses.count(400) == 5

    invoice = client.get(f"/api/v1/invoices/{iid}").json()
    assert invoice["credited_amount"] == 90.0
    assert invoice["status"] == "partially_credited"
