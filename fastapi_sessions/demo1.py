"""Runnable live-server demo for Week 6 FastAPI — Session 1.

Launch from the repository root:
    uv run uvicorn demo_app:app --reload

Interactive Docs once running:
    Swagger UI : http://127.0.0.1:8000/docs
    ReDoc      : http://127.0.0.1:8000/redoc
    OpenAPI    : http://127.0.0.1:8000/openapi.json
"""

from enum import StrEnum

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="Book Catalog Demo API",
    version="1.0.0",
    description="Synchronous FastAPI starter demo showcasing GET, POST, Pydantic validation, and Swagger UI.",
)


class Category(StrEnum):
    """Allowed book categories — shows up as a dropdown in Swagger UI."""

    AI = "ai"
    PYTHON = "python"
    DATA = "data"


class BookIn(BaseModel):
    """Request body schema for creating a new book."""

    title: str = Field(min_length=2, description="Book title")
    author: str = Field(min_length=2, description="Author name")
    pages: int = Field(gt=0, description="Total pages")
    category: Category = Field(default=Category.PYTHON, description="Book category")


BOOKS: list[dict] = [
    {
        "id": 1,
        "title": "Fluent Python",
        "author": "Luciano Ramalho",
        "pages": 1014,
        "category": "python",
    },
    {
        "id": 2,
        "title": "Hands-On Machine Learning",
        "author": "Aurelien Geron",
        "pages": 861,
        "category": "ai",
    },
]


@app.get("/")
def root() -> dict[str, str]:
    """Welcome endpoint."""
    return {"message": "Welcome to Week 6 FastAPI Session 1!"}


@app.get("/health")
def health() -> dict[str, str]:
    """Simple health check endpoint."""
    return {"status": "ok"}


@app.get("/books")
def list_books() -> dict[str, int | list[dict]]:
    """Return all books currently stored in memory."""
    return {"count": len(BOOKS), "books": BOOKS}


@app.post("/books", status_code=201)
def create_book(book: BookIn) -> dict:
    """Validate and add a new book to the in-memory list."""
    new_book = {"id": len(BOOKS) + 1, **book.model_dump(mode="json")}
    BOOKS.append(new_book)
    return new_book