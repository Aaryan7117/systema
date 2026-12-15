"""In-memory synthetic invoice ledger with exact Decimal arithmetic and idempotency."""

from __future__ import annotations

import threading
from decimal import Decimal, InvalidOperation
from uuid import uuid4


class BlankIdempotencyKeyError(ValueError):
    """Raised when an Idempotency-Key header is empty or whitespace-only."""


class IdempotencyConflictError(Exception):
    """Raised when an Idempotency-Key is reused with different parameters."""


_LOCK = threading.RLock()
_INVOICES: dict[str, dict] = {}
_CREDITS: list[dict] = []
_IDEMPOTENCY_RECORDS: dict[str, tuple[tuple[str, Decimal, str], dict]] = {}


def _to_decimal(value: object) -> Decimal:
    """Convert numeric or string input to a finite Decimal, rejecting booleans."""
    if isinstance(value, bool):
        raise TypeError("Boolean values are not valid monetary amounts")
    if isinstance(value, Decimal):
        parsed = value
    elif isinstance(value, (int, float)):
        parsed = Decimal(str(value))
    elif isinstance(value, str):
        stripped = value.strip()
        if not stripped:
            raise ValueError("Empty string is not a valid monetary amount")
        try:
            parsed = Decimal(stripped)
        except InvalidOperation as exc:
            raise ValueError(f"Invalid monetary amount: {value!r}") from exc
    else:
        raise TypeError(f"Unsupported monetary amount type: {type(value).__name__}")

    if not parsed.is_finite():
        raise ValueError("Non-finite monetary amounts are not allowed")
    return parsed


def reset_ledger() -> None:
    """Clear all in-memory invoices, credits, and idempotency records."""
    with _LOCK:
        _INVOICES.clear()
        _CREDITS.clear()
        _IDEMPOTENCY_RECORDS.clear()


def create_invoice(
    account_id: str,
    subtotal: Decimal | float | str,
    currency: str = "USD",
) -> dict:
    subtotal_dec = _to_decimal(subtotal)
    if subtotal_dec <= 0:
        raise ValueError("Invoice subtotal must be positive")

    invoice_id = f"inv_{uuid4().hex[:8]}"
    record = {
        "invoice_id": invoice_id,
        "account_id": account_id,
        "subtotal": subtotal_dec,
        "credited_amount": Decimal(0),
        "currency": currency,
        "status": "open",
    }
    with _LOCK:
        _INVOICES[invoice_id] = record
        return dict(record)


def get_invoice(invoice_id: str) -> dict | None:
    with _LOCK:
        record = _INVOICES.get(invoice_id)
        return dict(record) if record is not None else None


def remaining_balance(invoice: dict) -> Decimal:
    return _to_decimal(invoice["subtotal"]) - _to_decimal(invoice["credited_amount"])


def apply_credit_note_idempotent(
    invoice_id: str,
    amount: Decimal | float | str,
    note: str,
    idempotency_key: str | None = None,
) -> tuple[dict, bool]:
    """Apply a credit note with optional idempotency key; returns (credit, replayed)."""
    if idempotency_key is not None and not idempotency_key.strip():
        raise BlankIdempotencyKeyError("Idempotency-Key header cannot be blank")

    amount_dec = _to_decimal(amount)
    if amount_dec <= 0:
        raise ValueError("Credit amount must be positive")

    fingerprint = (invoice_id, amount_dec, note)
    with _LOCK:
        if idempotency_key is not None and idempotency_key in _IDEMPOTENCY_RECORDS:
            stored_fingerprint, stored_credit = _IDEMPOTENCY_RECORDS[idempotency_key]
            if stored_fingerprint != fingerprint:
                raise IdempotencyConflictError(
                    f"Idempotency-Key {idempotency_key!r} conflicts with previous request"
                )
            return dict(stored_credit), True

        invoice = _INVOICES.get(invoice_id)
        if invoice is None:
            raise KeyError(invoice_id)

        balance = remaining_balance(invoice)
        if amount_dec > balance:
            raise ValueError(f"Credit {amount_dec} exceeds remaining balance {balance}")

        invoice["credited_amount"] = invoice["credited_amount"] + amount_dec
        invoice["status"] = (
            "settled"
            if invoice["credited_amount"] >= invoice["subtotal"]
            else "partially_credited"
        )

        credit = {
            "credit_id": f"crd_{uuid4().hex[:8]}",
            "invoice_id": invoice_id,
            "amount": amount_dec,
            "note": note,
            "remaining_balance": invoice["subtotal"] - invoice["credited_amount"],
        }
        _CREDITS.append(credit)
        if idempotency_key is not None:
            _IDEMPOTENCY_RECORDS[idempotency_key] = (fingerprint, dict(credit))
        return dict(credit), False


def apply_credit_note(
    invoice_id: str,
    amount: Decimal | float | str,
    note: str,
) -> dict:
    """Apply a credit note without idempotency tracking."""
    credit, _ = apply_credit_note_idempotent(invoice_id, amount, note)
    return credit
