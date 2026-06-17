from pydantic import BaseModel
# Object model types
class User(BaseModel):
    id: int
    username: str
    email: str
    
    class Config:
        orm_mode = True
        
class Article(BaseModel):
    title: str
    content: str
    is_published: bool 
    # This is for models that will be used in the request and response validation objects.
    class Config:
        orm_mode = True

# Request and response models 
class UserRequest(BaseModel):
    username: str
    email: str
    password: str

class UserResponse(BaseModel):
    username: str
    email: str
    articles: list[Article] = []
    
    class Config:
        orm_mode = True


class ArticleRequest(BaseModel):
    title: str
    content: str
    is_published: bool = False
    author_id: int
    
class ArticleResponse(BaseModel):
    id: int
    title: str
    content: str
    is_published: bool
    author: User

    class Config:
        orm_mode = True
