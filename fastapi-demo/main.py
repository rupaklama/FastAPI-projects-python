from fastapi import FastAPI
from routers import blog_get, blog_post
from routers import user, article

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

# python -m uvicorn main:app --reload
# black routers/blog_post.py
