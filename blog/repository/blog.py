from sqlalchemy.orm import Session, joinedload
from .. import models, schemas
from fastapi import HTTPException, status, Response


def get_all(db: Session):
    blogs = db.query(models.Blog).options(
        joinedload(models.Blog.creator)).all()
    return blogs


def create(request: schemas.Blog, db: Session):
    new_blog = models.Blog(title=request.title,
                           body=request.body, user_id=request.user_id)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog


def show(id: int, db: Session):
    blog = db.query(models.Blog).options(joinedload(
        models.Blog.creator)).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f'Blog with the "{id}" is not available')
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {'detal': f'Blog with the "{id}" is not available'}
    return blog


def destroy(id: int, db: Session):
    blog = db.query(models.Blog).filter(models.Blog.id ==
                                        id)
    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f'Blog with the id of {id} was not found')
    blog.delete(synchronize_session=False)
    db.commit()
    return {'deleted'}


def update(id: int, request: schemas.Blog, db: Session):
    blog = db.query(models.Blog).options(joinedload(
        models.Blog.creator)).filter(models.Blog.id == id)
    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f'blog with id of {id}, not found')
    blog.update(request.model_dump(), synchronize_session=False)
    db.commit()
    return {'updated'}
