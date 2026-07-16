
from pathlib import Path
from fastapi.background import BackgroundTasks

from fastapi import APIRouter
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi.requests import Request
from custom_log import log


router = APIRouter(
    prefix="/templates",
    tags=["templates"]
)

TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates"
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))

@router.get("/products/{product_id}", response_class=HTMLResponse)
def get_product_template(product_id: str, request: Request, bt: BackgroundTasks):
    context = {
        "request": request,
        "product_id": product_id
    }
    # Add a background task to log the template call
    bt.add_task(log_template_call, f"Rendering product template for product_id: {product_id}")
    return templates.TemplateResponse(request=request, name="product.html", context=context)

def log_template_call(message: str):
    log("API", message)
