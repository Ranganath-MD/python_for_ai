from fastapi import Body, FastAPI

app = FastAPI()

BOOKS = [
  { "title": "book one", "author": "author 1", "category": "science"},
  { "title": "book two", "author": "author 2", "category": "Math"},
  { "title": "book three", "author": "author 3", "category": "social"},
  { "title": "book four", "author": "author 4", "category": "fiction"},
  { "title": "book five", "author": "author 5", "category": "novel"},
  { "title": "book six", "author": "author 6", "category": "science"},
]

# /books
@app.get("/books")
async def read_all_books():
  return BOOKS

# /books/book%20one
@app.get("/books/{book_title}")
async def get_book(book_title: str):
  for book in BOOKS:
    if(book_title.casefold() == book.get("title").casefold()):
      return book

# /books/?category=science
@app.get("/books/")
async def get_books_by_author(category: str):
  books_to_return = []
  for book in BOOKS:
    if(category.casefold() == book.get("category").casefold()):
      books_to_return.append(book)
  return books_to_return

# /books/?author={author}
@app.get("/books/author/")
async def get_books_by_author(author: str):
  books_to_return = []
  for book in BOOKS:
    if(author.casefold() == book.get("author").casefold()):
      books_to_return.append(book)
  return books_to_return

@app.post("/books/create_book")
async def create_book(new_book=Body()):
  BOOKS.append(new_book)
  return new_book

@app.put("/books/update_book")
async def update_book(new_book=Body()):
  for i in range(len(BOOKS)):
    if(BOOKS[i].get("title").casefold() == new_book.get("title").casefold()):
      BOOKS[i] = new_book

@app.delete("/books/{book_title}")
async def delete_book(book_title: str):
  for i in range(len(BOOKS)):
    if BOOKS[i].get("title").casefold() == book_title.casefold():
      BOOKS.pop(i)
      break