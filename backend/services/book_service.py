from utils.isbn import (
    validate_isbn,
    is_valid_isbn13,
    isbn10_to_isbn13,
)

from services.google_books import google_books_lookup

from database.books import (
    get_book_by_isbn,
    save_book,
)

from database.users import add_book_to_user


async def lookup_isbn(isbn: str, user_id: int | None = None) -> dict | None:

    isbn = validate_isbn(isbn)

    if is_valid_isbn13(isbn):
        isbn13 = isbn
        isbn10 = None

    else:
        isbn10 = isbn
        isbn13 = isbn10_to_isbn13(isbn)

    # 1. Check local database
    book = get_book_by_isbn(isbn13, isbn10)

    # 2. Google Books fallback
    if not book:

        book = await google_books_lookup(isbn)

        if not book:
            return None

        # 3. Save metadata
        book_id = save_book(book)

        if not book_id:
            return None

        book["id"] = book_id

    return book
