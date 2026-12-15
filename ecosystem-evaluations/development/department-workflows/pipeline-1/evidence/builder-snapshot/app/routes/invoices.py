from decimal import Decimal
from typing import Annotated

from fastapi import APIRouter, Header, HTTPException, Response
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel, BeforeValidator, Field

from app.services.ledger import (
    BlankIdempotencyKeyError,
    IdempotencyConflictError,
    _to_decimal,
    apply_credit_note_idempotent,
    create_invoice,
    get_invoice,
)

router = APIRouter(prefix="/invoices", tags=["invoices"])


def _coerce_decimal(value: object) -> Decimal:
    """Coerce incoming monetary payload values into a finite Decimal."""
    try:
        return _to_decimal(value)
    except TypeError as exc:
        raise ValueError(str(exc)) from exc


MoneyDecimal = Annotated[
    Decimal,
    BeforeValidator(_coerce_decimal),
    Field(gt=0, allow_inf_nan=False),
]


class CreateInvoiceRequest(BaseModel):
    account_id: str
    subtotal: MoneyDecimal
    currency: str = "USD"


class ApplyCreditRequest(BaseModel):
    amount: MoneyDecimal
    note: str = "credit_adjustment"


@router.post("", status_code=201)
def create_invoice_route(payload: CreateInvoiceRequest) -> dict:
    return jsonable_encoder(create_invoice(payload.account_id, payload.subtotal, payload.currency))


@router.get("/{invoice_id}")
def get_invoice_route(invoice_id: str) -> dict:
    invoice = get_invoice(invoice_id)
    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")
    return jsonable_encoder(invoice)


@router.post("/{invoice_id}/apply-credit")
def apply_credit_route(
    invoice_id: str,
    payload: ApplyCreditRequest,
    response: Response,
    idempotency_key: Annotated[str | None, Header(alias="Idempotency-Key")] = None,
) -> dict:
    if idempotency_key is not None and not idempotency_key.strip():
        raise HTTPException(status_code=422, detail="Idempotency-Key header cannot be blank")

    try:
        credit, replayed = apply_credit_note_idempotent(
            invoice_id,
            payload.amount,
            payload.note,
            idempotency_key=idempotency_key,
        )
    except BlankIdempotencyKeyError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except IdempotencyConflictError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Invoice not found") from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    if replayed:
        response.headers["X-Idempotent-Replay"] = "true"
    return jsonable_encoder(credit)
