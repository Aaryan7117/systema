from fastapi import FastAPI

from app.routes.orders import router as orders_router

app = FastAPI(title="QIQ Synthetic Orders API", version="0.1.0")
app.include_router(orders_router, prefix="/api/v1")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
