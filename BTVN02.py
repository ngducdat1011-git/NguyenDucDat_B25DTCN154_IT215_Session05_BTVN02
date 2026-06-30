""" 
Input:
-product_id (lấy từ URL path) — sản phẩm cần cập nhật
-Body request gồm: code, name, price, stock — toàn bộ thông tin mới của sản phẩm

Output thành công: trả về object sản phẩm sau khi đã cập nhật (gồm id, code, name, price, stock), kèm status code 200.
Output thất bại: trả về JSON dạng {"detail": "..."} với status code phù hợp (404 nếu không tìm thấy sản phẩm, 400 nếu vi phạm quy tắc nghiệp vụ như trùng code, tên rỗng, giá ≤ 0, hoặc stock < 0).
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5}
]


class ProductUpdate(BaseModel):
    code: str
    name: str
    price: float
    stock: int


@app.put("/products/{product_id}")
def update_product(product_id: int, data: ProductUpdate):
    product = None
    for p in products:
        if p["id"] == product_id:
            product = p
            break

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    for p in products:
        if p["code"] == data.code and p["id"] != product_id:
            raise HTTPException(status_code=400, detail="Product code already exists")

    if not data.name.strip():
        raise HTTPException(status_code=400, detail="Product name cannot be empty")

    if data.price <= 0:
        raise HTTPException(status_code=400, detail="Price must be greater than 0")

    if data.stock < 0:
        raise HTTPException(status_code=400, detail="Stock must be greater than or equal to 0")

    product["code"] = data.code
    product["name"] = data.name
    product["price"] = data.price
    product["stock"] = data.stock

    return product