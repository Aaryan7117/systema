from fastapi import FastAPI

from app.routes.invoices import router as invoices_router

app = FastAPI(title="QIQ Synthetic Invoices API", version="0.1.0")
app.include_router(invoices_router, prefix="/api/v1")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
