from typing import List, Optional
from sqlalchemy.orm import Session
from src.models.book import Book, Author
from src.schemas.book_schemas import BookCreate, BookResponse


def add_book(session: Session, book_create: BookCreate) -> BookResponse:
    if book_create.author_id is None:
        raise ValueError("Author ID is required to create a book.")
    author_exists = session.query(Author).filter(
        Author.id == book_create.author_id).first()
    if not author_exists:
        raise ValueError(
            f"Author with ID {book_create.author_id} does not exist.")

    book = Book(**book_create.model_dump())
    session.add(book)
    session.commit()
    session.refresh(book)
    return BookResponse.model_validate(book)


def update_book(session: Session, book_id: int, book_update: BookCreate) -> Optional[BookResponse]:
    if book_update.author_id is None:
        raise ValueError("Author ID is required to update a book.")
    author_exists = session.query(Author).filter(
        Author.id == book_update.author_id).first()
    if not author_exists:
        raise ValueError(
            f"Author with ID {book_update.author_id} does not exist.")

    stmt = session.query(Book).where(Book.id == book_id)
    existing_book = session.scalars(stmt).first()

    if existing_book is None:
        return None
    for key, value in book_update.model_dump().items():
        setattr(existing_book, key, value)
    session.commit()
    session.refresh(existing_book)
    return BookResponse.model_validate(existing_book)


def delete_book(session: Session, book_id: int) -> Optional[BookResponse]:
    stmt = session.query(Book).where(Book.id == book_id)
    existing_book = session.scalars(stmt).one_or_none()

    if existing_book is None:
        return None
    session.delete(existing_book)
    session.commit()
    return BookResponse.model_validate(existing_book)


def get_book(session: Session, book_id: int) -> Optional[BookResponse]:
    stmt = session.query(Book).where(Book.id == book_id)
    existing_book = session.scalars(stmt).one_or_none()

    if existing_book is None:
        return None
    return BookResponse.model_validate(existing_book)


def get_all_books(session: Session) -> List[BookResponse]:
    stmt = session.query(Book)
    books = session.scalars(stmt).all()
    return [BookResponse.model_validate(book) for book in books]
