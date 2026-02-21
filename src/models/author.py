from src.database.database import Base
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from typing import List

class Author(Base):
  __tablename__ = "authors"

  id: Mapped[int] = mapped_column(primary_key=True)
  name: Mapped[str] = mapped_column(String(50))
  email: Mapped[str] = mapped_column(String(100), unique=True)
  created_at: Mapped[datetime] = mapped_column(default=datetime.now)
  updated_at: Mapped[datetime] = mapped_column(default=datetime.now, onupdate=datetime.now)

  books: Mapped[List["Book"]] = relationship("Book", back_populates="author")
