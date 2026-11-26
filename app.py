"""A synthetic product API for testing API Drift inputs."""

from fastapi import FastAPI
from pydantic import BaseModel


class Health(BaseModel):
    status: str


class Product(BaseModel):
    id: int
    name: str
    price: float
    in_stock: bool


app = FastAPI(title="Mini Product API", version="1.0.0")


@app.get("/health", response_model=Health)
def health():
    return {"status": "ok"}


@app.get("/product", response_model=Product)
def product():
    return {"id": 101, "name": "Demo cup", "price": 12.5, "in_stock": True}
