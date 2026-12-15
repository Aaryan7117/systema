"""In-memory synthetic billing service with seeded rounding & idempotency bugs."""

from __future__ import annotations

from uuid import uuid4

_ORDERS: dict[str, dict] = {}
_REFUNDS: list[dict] = []


def reset_store() -> None:
    _ORDERS.clear()
    _REFUNDS.clear()


def create_order(customer_id: str, amount: float, currency: str = "INR") -> dict:
    order_id = f"ord_{uuid4().hex[:8]}"
    record = {
        "order_id": order_id,
        "customer_id": customer_id,
        "amount": amount,
        "refunded_amount": 0.0,
        "currency": currency,
        "status": "paid",
    }
    _ORDERS[order_id] = record
    return record


def get_order(order_id: str) -> dict | None:
    return _ORDERS.get(order_id)


def calculate_remaining_refundable(order: dict) -> float:
    # Seeded bug 1: binary float subtraction can produce 0.09999999999999998
    return order["amount"] - order["refunded_amount"]


def process_refund(order_id: str, amount: float, reason: str) -> dict:
    order = _ORDERS.get(order_id)
    if order is None:
        raise KeyError(order_id)

    remaining = calculate_remaining_refundable(order)
    if amount > remaining:
        raise ValueError(f"Refund {amount} exceeds remaining {remaining}")

    # Seeded bug 2: float accumulation + no idempotency-key deduplication
    order["refunded_amount"] = order["refunded_amount"] + amount
    if order["refunded_amount"] >= order["amount"]:
        order["status"] = "refunded"
    else:
        order["status"] = "partially_refunded"

    refund = {
        "refund_id": f"ref_{uuid4().hex[:8]}",
        "order_id": order_id,
        "amount": amount,
        "reason": reason,
        "remaining": order["amount"] - order["refunded_amount"],
    }
    _REFUNDS.append(refund)
    return refund
