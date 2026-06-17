from fastapi import APIRouter, Query, Body, Path
from pydantic import BaseModel
from typing import Optional, List, Dict

router = APIRouter(prefix="/blog", tags=["blog"])

# Custom subtype class for nested models in the BlogModel
class Image(BaseModel):
    url: str
    alias: str

class BlogModel(BaseModel):
    title: str
    content: str
    published: Optional[bool] = None
    tags: List[str] = []
    metadata: Dict[str, str] = {"key": "value"}
    image: Optional[Image] = None


@router.post("/new/{blog_id}")
def create_blog(blog: BlogModel, blog_id: int, version: int = 1):
    return {
        "message": f"Blog created successfully with id: {blog_id}, version - {version}",
        "blog": blog
    }


@router.post("/new/{blog_id}/comment/{comment_id}")
def create_comment(
    blog: BlogModel,
    blog_id: int,
    # with Path we can add validation and metadata for documentation purposes, the ... means it's required
    comment_id: int = Path(..., title="Comment ID", description="The ID of the comment", gt=0, lt=10),
    # Query(...) means the parameter is required and the rest are metadata for documentation
    # comment_id: int = Query(..., title="Comment ID", description="The ID of the comment", gt=0),
    # default value for content is "hi there" 
    content: str = Body(..., min_length=5, max_length=100),
    title: str = Query(..., title="Title", description="The title of the comment", min_length=3, max_length=50),
    # v is an optional list of strings, with metadata for documentation
    v: Optional[List[str]] = Query(None, title="Version", description="The version of the comment")
):
    message = (
        f"Comment created successfully with id: {comment_id} "
        f"for blog id: {blog_id} "
        f"with content: {content} "
        f"with title: {title} "
        f"with version: {v}"
    )
    return {
        "message": message,
        "blog": blog
    }


def required_functionality():
    return "This is a required functionality that should not be deleted."
