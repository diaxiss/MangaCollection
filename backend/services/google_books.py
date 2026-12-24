
import asyncio
import httpx
from config import settings

from utils.isbn import (
    validate_isbn,
    is_valid_isbn13,
    isbn10_to_isbn13,
)


GOOGLE_BOOKS_URL = "https://www.googleapis.com/books/v1/volumes"

MAX_RETRIES = 4
BASE_DELAY = 2


async def google_books_lookup(isbn: str) -> dict | None:

    isbn = validate_isbn(isbn)

    params = {"q": f"isbn:{isbn}",
        "key": settings.google_books_api_key
    }

    async def attempt_google_books():
        response = await client.get(
            GOOGLE_BOOKS_URL,
            params=params
        )

        # Rate limit or temporary server error
        if response.status_code == 429 or response.status_code >= 500:

            if attempt == MAX_RETRIES - 1:
                raise RuntimeError(
                    f"Google Books API unavailable "
                    f"(HTTP {response.status_code})"
                )

            retry_after = response.headers.get("Retry-After")

            try:
                delay = (
                    float(retry_after)
                    if retry_after
                    else BASE_DELAY * (2 ** attempt)
                )
            except ValueError:
                delay = BASE_DELAY * (2 ** attempt)

            await asyncio.sleep(min(delay, 30))
            return -1

        response.raise_for_status()

        data = response.json()
        return data

    try:
        async with httpx.AsyncClient(timeout=15) as client:

            for attempt in range(MAX_RETRIES):

                try:
                    data = await attempt_google_books()
                    if data == -1:
                        continue
                    else:
                        break

                except httpx.TimeoutException as error:

                    if attempt == MAX_RETRIES - 1:
                        raise RuntimeError(
                            "Google Books API timeout"
                        ) from error

                    await asyncio.sleep(
                        BASE_DELAY * (2 ** attempt)
                    )

                except httpx.RequestError as error:

                    if attempt == MAX_RETRIES - 1:
                        raise RuntimeError(
                            f"Google Books connection failed: {error}"
                        ) from error

                    await asyncio.sleep(
                        BASE_DELAY * (2 ** attempt)
                    )

                except httpx.HTTPStatusError as error:
                    raise RuntimeError(
                        f"Google Books API request failed: "
                        f"HTTP {error.response.status_code}"
                    ) from error

    except httpx.HTTPError as error:
        raise RuntimeError(
            f"Google Books API request failed: {error}"
        ) from error

    items = data.get("items", [])

    if not items:
        return None

    for item in items:

        info = item.get("volumeInfo", {})

        identifiers = info.get("industryIdentifiers", [])

        isbn13 = None
        isbn10 = None

        for identifier in identifiers:

            identifier_type = identifier.get("type")
            identifier_value = identifier.get("identifier")

            if identifier_type == "ISBN_13":
                isbn13 = identifier_value

            elif identifier_type == "ISBN_10":
                isbn10 = identifier_value

        if isbn13 and not is_valid_isbn13(isbn13):
            isbn13 = None

        if isbn10:
            try:
                isbn10 = validate_isbn(isbn10)
            except ValueError:
                isbn10 = None

        if not isbn13 and isbn10:
            isbn13 = isbn10_to_isbn13(isbn10)

        if not isbn10 and isbn13:
            isbn10 = None

        if isbn13 or isbn10:

            image_links = info.get("imageLinks", {})

            return {
                "google_volume_id": item.get("id"),
                "isbn13": isbn13,
                "isbn10": isbn10,
                "title": info.get("title"),
                "subtitle": info.get("subtitle"),
                "authors": info.get("authors", []),
                "publisher": info.get("publisher"),
                "published_date": info.get("publishedDate"),
                "description": info.get("description"),
                "page_count": info.get("pageCount"),
                "language": info.get("language"),
                "categories": info.get("categories", []),
                "cover_url": image_links.get("thumbnail"),
                "preview_url": info.get("previewLink"),
                "source": "google_books"
            }

    return None
