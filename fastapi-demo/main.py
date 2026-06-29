from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from routers import blog_get, blog_post
from routers import user, article, product
from auth import authentication
from exceptions import CustomException

# Ensure models are imported so that they are registered with the ORM
from db import models
# Import the engine to create the database tables
from db.database import engine

# Create the database tables
models.Base.metadata.create_all(bind=engine)


app = FastAPI()

@app.get("/")
def index():
    return {"Hello": "World"}
  

app.include_router(blog_get.router)
app.include_router(blog_post.router)
app.include_router(user.router)
app.include_router(article.router)
app.include_router(product.router)
app.include_router(authentication.router)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.exception_handler(CustomException)
def custom_exception_handler(request, exc: CustomException):
    return JSONResponse(
        status_code=400,
        content={"message": exc.message}
    )

# python -m uvicorn main:app --reload
# black routers/blog_post.py
