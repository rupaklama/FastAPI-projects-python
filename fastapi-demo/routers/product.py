from typing import Optional

from fastapi import APIRouter, Form, Response, Header, Cookie
from custom_log import log

import time

router = APIRouter(
    prefix="/products",
    tags=["products"]
)

product = ['watch', 'phone', 'laptop']

async def time_consuming_operation():
    # Simulate a time-consuming operation
    time.sleep(5)
    return "Operation completed"

# custom responses for different use cases, such as returning plain text, JSON, or other media types

@router.get("/all")
async def get_products():
    await time_consuming_operation()  
    log(tag="GET /products/all", message="Fetching all products")
    data = ", ".join(product)
    response = Response(content=data, media_type="text/plain")
    response.set_cookie(key="my_cookie", value="cookie_value")
    return response
 
# endpoint to get products with a custom header
@router.get("/with-header")
def get_products_with_header(
    response: Response,
    custom_header: Optional[str] = Header(None),
    test_cookie: Optional[str] = Cookie(None)
):
    data = ", ".join(product)
    response.content = data
    response.media_type = "text/plain"
    response.status_code = 200
    if custom_header:
        response.headers["X-Custom-Header"] = custom_header
    if test_cookie:
        response.set_cookie(key="test_cookie", value=test_cookie)
    return response
  

@router.get("/{product_id}")
def get_product(product_id: int):
    if 0 <= product_id < len(product):
        return Response(content=product[product_id], media_type="text/plain")
    return Response(content="Product not found", media_type="text/plain", status_code=404)

# Form data
@router.post("/form")
def create_product(name: str = Form(...)):
    product.append(name)
    return {"message": "Product created successfully", "product": name}
