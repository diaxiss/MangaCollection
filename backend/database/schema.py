from database.connection import get_connection


def init_db():
    with get_connection() as con:

        con.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                google_volume_id TEXT UNIQUE,
                isbn13 TEXT UNIQUE,
                isbn10 TEXT UNIQUE,
                title TEXT,
                subtitle TEXT,
                authors TEXT,
                publisher TEXT,
                published_date TEXT,
                description TEXT,
                page_count INTEGER,
                language TEXT,
                categories TEXT,
                cover_url TEXT,
                preview_url TEXT,
                source TEXT DEFAULT 'google_books'
            )
        """)

        con.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL
            )
        """)

        con.execute("""
            CREATE TABLE IF NOT EXISTS user_books (
                book_id INTEGER NOT NULL,
                user_id INTEGER NOT NULL,

                PRIMARY KEY (user_id, book_id),

                FOREIGN KEY (user_id)
                    REFERENCES users(id)
                    ON DELETE CASCADE,

                FOREIGN KEY (book_id)
                    REFERENCES books(id)
                    ON DELETE CASCADE
            )
        """)

        con.execute("""
            CREATE INDEX IF NOT EXISTS idx_books_isbn13
            ON books(isbn13)
        """)

        con.execute("""
            CREATE INDEX IF NOT EXISTS idx_books_isbn10
            ON books(isbn10)
        """)

if __name__ == '__main__':
    init_db()