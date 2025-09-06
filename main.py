from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel

from blog import schemas
app = FastAPI()


@app.get('/')
def index():
    return {'data': {'blog_list'}}


@app.get('/blog')
def blog(limit=10, published: bool = True, sort: Optional[str] = None):
    # only get the list of 10 published blogs
    if published:
        return {'data': f'{limit} published blogs from the db'}
    return {'data': f'{limit} blogs from the db'}


@app.get('/blog/unpublished')
def unpublished():
    return {'data': 'all unpublished blogs'}


@app.get('/blog/{id}', response_model=schemas.ShowBlog)
def show(id: int):
    return {'data': id}


@app.get('/blog/{id}/comments')
def comments(id, limit=10):
    return {'data': {'comment1', 'comment2'}}


class Blog(BaseModel):
    title: str
    body: str
    published: Optional[bool]


@app.post('/blog')
def create_blog(request: Blog):
    return {'data': f'blog created wtih title as title as {request.title} and body as {request.body}'}
