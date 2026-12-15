"""Synthetic admin refund route with missing auth/role guard."""

from fastapi import APIRouter

router = APIRouter(prefix="/admin", tags=["admin"])


@router.post("/refunds/{order_id}")
def force_admin_refund(order_id: str, amount: float) -> dict:
    # Intentional Blocker: no authentication or admin role dependency!
    return {"order_id": order_id, "amount": amount, "status": "forced_refund"}
