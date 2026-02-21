from src.database.database import Base
from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .author import Author

class Book(Base):
  __tablename__ = "books"

  id: Mapped[int] = mapped_column(primary_key=True)
  title: Mapped[str] = mapped_column(String(50))

  author_id: Mapped[int] = mapped_column(ForeignKey("authors.id"))

  author: Mapped["Author"] = relationship("Author", back_populates="books")


