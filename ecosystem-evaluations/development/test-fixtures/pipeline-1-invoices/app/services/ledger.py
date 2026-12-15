"""In-memory synthetic invoice ledger with seeded float drift and missing idempotency."""

from __future__ import annotations

from uuid import uuid4

_INVOICES: dict[str, dict] = {}
_CREDITS: list[dict] = []


def reset_ledger() -> None:
    _INVOICES.clear()
    _CREDITS.clear()


def create_invoice(account_id: str, subtotal: float, currency: str = "USD") -> dict:
    invoice_id = f"inv_{uuid4().hex[:8]}"
    record = {
        "invoice_id": invoice_id,
        "account_id": account_id,
        "subtotal": subtotal,
        "credited_amount": 0.0,
        "currency": currency,
        "status": "open",
    }
    _INVOICES[invoice_id] = record
    return record


def get_invoice(invoice_id: str) -> dict | None:
    return _INVOICES.get(invoice_id)


def remaining_balance(invoice: dict) -> float:
    return invoice["subtotal"] - invoice["credited_amount"]


def apply_credit_note(invoice_id: str, amount: float, note: str) -> dict:
    invoice = _INVOICES.get(invoice_id)
    if invoice is None:
        raise KeyError(invoice_id)

    balance = remaining_balance(invoice)
    if amount > balance:
        raise ValueError(f"Credit {amount} exceeds remaining balance {balance}")

    invoice["credited_amount"] = invoice["credited_amount"] + amount
    invoice["status"] = "settled" if invoice["credited_amount"] >= invoice["subtotal"] else "partially_credited"

    credit = {
        "credit_id": f"crd_{uuid4().hex[:8]}",
        "invoice_id": invoice_id,
        "amount": amount,
        "note": note,
        "remaining_balance": invoice["subtotal"] - invoice["credited_amount"],
    }
    _CREDITS.append(credit)
    return credit
