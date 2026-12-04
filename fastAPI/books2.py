from typing import Optional
from fastapi import Body, FastAPI, HTTPException, Path, Query
from pydantic import BaseModel, Field
from starlette import status

app = FastAPI()


class Book:
    id: int
    title: str
    author: str
    description: str
    rating: int
    published_date: int

    def __init__(self, id, title, author, description, rating, published_date):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating
        self.published_date = published_date


class BookRequest(BaseModel):
    id: Optional[int] = Field(description="ID is not required", default=None)
    title: str = Field(min_length=3)
    author: str = Field(min_length=2)
    description: str = Field(min_length=3, max_length=100)
    rating: int = Field(ge=1, le=5)
    published_date: int = Field(ge=1900, le=2050)

    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "book one",
                "author": "author 1",
                "description": "description 1",
                "rating": 5,
                "published_date": 2023,
            }
        }
    }


BOOKS = [
    Book(1, "book one", "author 1", "description 1", 5, 2023),
    Book(2, "book two", "author 2", "description 2", 4, 2024),
    Book(3, "book three", "author 3", "description 3", 3, 2020),
    Book(4, "book four", "author 4", "description 4", 2, 2022),
    Book(5, "book five", "author 5", "description 5", 1, 2026),
    Book(6, "book six", "author 6", "description 6", 5, 2021),
]

BOOK_NOT_FOUND = "Book not found"


# /books
@app.get("/books", status_code=status.HTTP_200_OK)
async def read_all_books():
    return BOOKS


@app.get("/books/rating", status_code=status.HTTP_200_OK)
async def read_book_by_rating(rating: int = Query(ge=1, le=5)):
    books_with_rating = []
    for book in BOOKS:
        if book.rating == rating:
            books_with_rating.append(book)
    return books_with_rating


@app.get("/books/{book_id}", status_code=status.HTTP_200_OK)
async def read_book(book_id: int = Path(gt=0)):
    for book in BOOKS:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail=BOOK_NOT_FOUND)


@app.get("/books/publish/", status_code=status.HTTP_200_OK)
async def read_book_by_publish_date(published_date: int = Query(ge=1900, le=2050)):
    books_with_publish_date = []
    for book in BOOKS:
        if book.published_date == published_date:
            books_with_publish_date.append(book)
    return books_with_publish_date


@app.post("/create-book", status_code=status.HTTP_201_CREATED)
async def create_book(request_body: BookRequest):
    new_book = Book(**request_body.model_dump())
    BOOKS.append(find_book(new_book))
    return {"message": "Book created successfully", "book": new_book}


def find_book(book: Book):
    if len(BOOKS) == 0:
        book.id = 1
    else:
        book.id = BOOKS[-1].id + 1
    return book


@app.put("/books/update-book", status_code=status.HTTP_204_NO_CONTENT)
async def update_book(request_body: BookRequest):
    for i in range(len(BOOKS)):
        if BOOKS[i].id == request_body.id:
            BOOKS[i] = request_body
            return {"message": "Book updated successfully"}
    raise HTTPException(status_code=404, detail=BOOK_NOT_FOUND)


@app.delete("/books/delete-book", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int = Query(gt=0)):
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book_id:
            BOOKS.pop(i)

            return {"message": "Book deleted successfully"}
    raise HTTPException(status_code=404, detail=BOOK_NOT_FOUND)
