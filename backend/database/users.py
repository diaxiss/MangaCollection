from .connection import get_connection
from .utils import serialize


def create_user(name: str):
    with get_connection() as con:
        cursor = con.execute(
            "INSERT INTO users (name) VALUES (?)",
            (name,)
        )

        return cursor.lastrowid


def get_user(user_id: int):
    with get_connection() as con:
        row = con.execute(
            "SELECT * FROM users WHERE id = ?",
            (user_id,)
        ).fetchone()
        if row: 
            return dict(row)
        else:
            raise LookupError("User not found")


def add_book_to_user(user_id: int, isbn: int):
    with get_connection() as con:

        user = con.execute(
            "SELECT id FROM users WHERE id = ?",
            (user_id,)
        ).fetchone()

        if not user:
            raise ValueError("User not found")

        book_id = con.execute('''
            SELECT id FROM books WHERE isbn13 = ? 
        ''', (isbn,)).fetchone()[0]

        con.execute("""
            INSERT OR IGNORE INTO user_books (
                user_id,
                book_id
            )
            VALUES (?, ?)
        """, (user_id, book_id))


def remove_book_from_user(user_id: int, isbn: int):
    with get_connection() as con:

        user = con.execute(
            "SELECT id FROM users WHERE id = ?",
            (user_id,)
        ).fetchone()

        if not user:
            raise ValueError("User not found")

        book_id = con.execute('''
            SELECT id FROM books
            WHERE isbn13 = ?
        ''', (isbn,)).fetchone()[0]

        con.execute('''
            DELETE FROM user_books
            WHERE user_id = ? AND book_id = ?
        ''', (user_id, book_id))


def get_user_collection(user_id: int) -> dict:
    with get_connection() as con:
        user = con.execute(
            "SELECT id FROM users WHERE id = ?",
            (user_id,)
        ).fetchone()

        if not user:
            raise ValueError("User not found")
        
        collection = con.execute('''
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
            JOIN user_books ub
                ON b.id = ub.book_id
            WHERE ub.user_id = ?
        ''', (user_id,)).fetchall()

        collection = serialize(collection , owned=True)
        return collection