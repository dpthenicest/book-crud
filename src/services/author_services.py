from typing import List, Optional
from sqlalchemy.orm import Session
from src.models.author import Author
from src.schemas.author_schemas import AuthorCreate, AuthorResponse


def add_author(session: Session, author_create: AuthorCreate) -> AuthorResponse:
    author = Author(**author_create.model_dump())
    session.add(author)
    session.commit()
    session.refresh(author)
    return AuthorResponse.model_validate(author)

def update_author(session: Session, author_id: int, author_update: AuthorCreate) -> Optional[AuthorResponse]:
    stmt = session.query(Author).where(Author.id == author_id)
    existing_author = session.scalars(stmt).first()

    if existing_author is None:
        return None
    for key, value in author_update.model_dump().items():
        setattr(existing_author, key, value)
    session.commit()
    session.refresh(existing_author)
    return AuthorResponse.model_validate(existing_author)

def delete_author(session: Session, author_id: int) -> Optional[AuthorResponse]:
    stmt = session.query(Author).where(Author.id == author_id)
    existing_author = session.scalars(stmt).one_or_none()

    if existing_author is None:
        return None
    session.delete(existing_author)
    session.commit()
    return AuthorResponse.model_validate(existing_author)

def get_author(session: Session, author_id: int) -> Optional[AuthorResponse]:
    stmt = session.query(Author).where(Author.id == author_id)
    existing_author = session.scalars(stmt).one_or_none()

    if existing_author is None:
        return None
    return AuthorResponse.model_validate(existing_author)

def get_all_authors(session: Session) -> List[AuthorResponse]:
    authors = session.query(Author).all()
    return [AuthorResponse.model_validate(author) for author in authors]