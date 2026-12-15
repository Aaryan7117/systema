from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.billing import create_order, get_order, process_refund

router = APIRouter(prefix="/orders", tags=["orders"])


class CreateOrderRequest(BaseModel):
    customer_id: str
    amount: float = Field(gt=0)
    currency: str = "INR"


class RefundRequest(BaseModel):
    amount: float = Field(gt=0)
    reason: str = "customer_request"


@router.post("", status_code=201)
def create_order_route(payload: CreateOrderRequest) -> dict:
    return create_order(payload.customer_id, payload.amount, payload.currency)


@router.get("/{order_id}")
def get_order_route(order_id: str) -> dict:
    order = get_order(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


@router.post("/{order_id}/refund")
def refund_order_route(order_id: str, payload: RefundRequest) -> dict:
    try:
        return process_refund(order_id, payload.amount, payload.reason)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Order not found") from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
