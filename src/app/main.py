from fastapi import FastAPI
from src.app.schemas import Order

app = FastAPI(title="Orders API", version="0.1.0")


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/orders", status_code=201)
def create_order(order: Order):
    return {"message": "order valid", "order": order}