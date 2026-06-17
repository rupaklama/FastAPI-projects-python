from fastapi import APIRouter, HTTPException, status, Response, Depends
from enum import Enum
from routers.blog_post import required_functionality

router = APIRouter(prefix="/blog", tags=["blog"])


@router.get(
    "/all",
    # tags are used for grouping endpoints in the documentation
    # tags=["blog"],
    # summary and description are used for documentation purposes
    summary="Get all blogs",
    description="Get all blogs with pagination support",
    response_description="A list of blogs",
)
def get_all_blogs(page: int = 1, page_size: int = 10, req_param: dict = Depends(required_functionality)):
    return {"Blogs": f"All blogs on page {page} with page size {page_size}", "Required Functionality": req_param}


# Type hint
class BlogType(str, Enum):
    short = "short"
    story = "story"
    howto = "howto"


# predefined types
@router.get("/type/{blog_type}")
def get_blog_by_type(blog_type: BlogType):
    return {"Blog Type": blog_type}


# path parameter
@router.get("/{blog_id}")
def get_blog(blog_id: int, response: Response):
    # This doc string is used for documentation purposes as with the 'description' parameters in the decorator.
    """In a real application, you would fetch the blog from the database using the id."""
    if blog_id > 5:
        response.status_code = status.HTTP_404_NOT_FOUND
        return {"Error": f"Blog with id {blog_id} not found"}
    else:
        response.status_code = status.HTTP_200_OK
        return {"Blog ID": blog_id}


# query parameter
@router.get("/")
def get_blog_by_id(blog_id: int):
    return {"Blog ID": blog_id}


