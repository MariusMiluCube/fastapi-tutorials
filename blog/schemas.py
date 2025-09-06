from pydantic import BaseModel
from typing import List, Optional


class Blog(BaseModel):
    title: str
    body: str
    user_id: int

    class Config():
        from_attributes = True


class User(BaseModel):
    username: str
    email: str
    password: str


class ShowUser(BaseModel):
    username: str
    email: str
    blogs: List[Blog]

    class Config():
        from_attributes = True


class ShowBlog(Blog):
    creator: ShowUser

    class Config():
        from_attributes = True


class Login(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: Optional[str] = None
