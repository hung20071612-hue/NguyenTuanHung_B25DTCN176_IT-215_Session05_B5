from fastapi import FastAPI, Path
from typing import Annotated
from pydantic import BaseModel


products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "is_active": True},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "is_active": True},
    {"id": 3, "code": "SP003", "name": "Monitor", "price": 2500000, "is_active": False}
]

app = FastAPI()
class ProductUpdate(BaseModel):
    is_active: bool


@app.patch("/products/{product_id}")
def update_product_info(
    product_id: Annotated[int, Path(gt=0)],
    body: ProductUpdate
):
    prd = next((p for p in products if p["id"] == product_id), None)

    if not prd:
        return {"detail": "Product not found"}

    prd["is_active"] = body.is_active

    return {
        "message": "Cập nhật thành công",
        "data": prd
    }