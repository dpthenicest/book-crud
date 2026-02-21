from typing import List, Optional
from sqlalchemy.orm import Session
from src.schemas.author_schemas import AuthorCreate, AuthorResponse
from src.services import author_services
from src.database.database import get_session
from fastapi import APIRouter, Depends, HTTPException

author_router = APIRouter(
  prefix="/api/authors",
  tags=["authors"]
)

@author_router.get("/", response_model=List[AuthorResponse])
def get_authors(session: Session = Depends(get_session)):
  return author_services.get_all_authors(session)

@author_router.get("/{author_id}", response_model=AuthorResponse)
def get_author(author_id: int, session: Session = Depends(get_session)):
  author = author_services.get_author(session, author_id)
  if author is None:
    raise HTTPException(status_code=404, detail="Author not found")
  return author

@author_router.post("/", response_model=AuthorResponse)
def add_author(author: AuthorCreate, session: Session = Depends(get_session)):
  return author_services.add_author(session, author)

@author_router.put("/{author_id}", response_model=AuthorResponse)
def update_author(author_id: int, author_update: AuthorCreate, session: Session = Depends(get_session)):
  updated_author = author_services.update_author(session, author_id, author_update)
  if updated_author is None:
    raise HTTPException(status_code=404, detail="Author not found")
  return updated_author

@author_router.delete("/{author_id}", response_model=AuthorResponse)
def delete_author(author_id: int, session: Session = Depends(get_session)):
  deleted_author = author_services.delete_author(session, author_id)
  if deleted_author is None:
    raise HTTPException(status_code=404, detail="Author not found")
  return deleted_author

