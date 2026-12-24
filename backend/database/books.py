
import json

from .connection import get_connection
from .utils import serialize

def get_all_books():
    with get_connection() as con:
        books = con.execute('''
            SELECT 
                b.id,
                b.google_volume_id,
                b.isbn13,
                b.isbn10,
                b.title,
                b.subtitle,
                b.authors,
                b.publisher,
                b.published_date,
                b.description,
                b.page_count,
                b.language,
                b.categories,
                b.cover_url,
                b.preview_url,
                b.source
            FROM books b
        ''').fetchall()

        books = serialize(books)
        return books


def get_book_by_isbn(isbn13=None, isbn10=None):
    conditions = []
    values = []

    if isbn13:
        conditions.append("isbn13 = ?")
        values.append(isbn13)

    if isbn10:
        conditions.append("isbn10 = ?")
        values.append(isbn10)

    if not conditions:
        return None

    with get_connection() as con:
        row = con.execute(
            "SELECT * FROM books WHERE "
            + " OR ".join(conditions)
            + " LIMIT 1",
            values
        ).fetchone()

        if not row:
            return None

        book = dict(row)

        # Convert JSON strings into Python lists
        book["authors"] = json.loads(book["authors"]) if book["authors"] else []
        book["categories"] = json.loads(book["categories"]) if book["categories"] else []

        return book


def save_book(book: dict):

    columns = [
        "google_volume_id", "isbn13", "isbn10",
        "title", "subtitle", "authors", "publisher",
        "published_date", "description", "page_count",
        "language", "categories", "cover_url",
        "preview_url", "source"
    ]

    values = [
        book.get("google_volume_id"),
        book.get("isbn13"),
        book.get("isbn10"),
        book.get("title"),
        book.get("subtitle"),

        json.dumps(book.get("authors") or [], ensure_ascii=False),

        book.get("publisher"),
        book.get("published_date"),
        book.get("description"),
        book.get("page_count"),
        book.get("language"),

        json.dumps(book.get("categories") or [], ensure_ascii=False),

        book.get("cover_url"),
        book.get("preview_url"),
        book.get("source", "google_books")
    ]

    conditions = []
    lookup_values = []

    for column in ("google_volume_id", "isbn13", "isbn10"):
        value = book.get(column)

        if value:
            conditions.append(f"{column} = ?")
            lookup_values.append(value)

    with get_connection() as con:

        if conditions:
            existing = con.execute(
                f'''SELECT id FROM books WHERE
                {" OR ".join(conditions)}
                 LIMIT 1''',
                lookup_values
            ).fetchone()

            if existing:
                return existing["id"]

        placeholders = ", ".join("?" for _ in columns)

        cursor = con.execute(
            f"""
            INSERT OR IGNORE INTO books ({", ".join(columns)})
            VALUES ({placeholders})
            """,
            values
        )

        if cursor.lastrowid:
            return cursor.lastrowid

        if conditions:
            existing = con.execute(
                f'''SELECT id FROM books WHERE 
                {" OR ".join(conditions)}
                LIMIT 1''',
                lookup_values
            ).fetchone()

            if existing:
                return existing["id"]

        return None
