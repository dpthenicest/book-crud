import os
from fastapi import FastAPI
from src.routers.book_routes import book_router
from src.routers.author_routes import author_router
from dotenv import load_dotenv

load_dotenv()
app = FastAPI(debug=os.getenv('DEBUG', 'False').lower() == "true")
app.include_router(book_router)
app.include_router(author_router)

