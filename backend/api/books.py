
from fastapi import APIRouter, HTTPException, Query

from services.book_service import lookup_isbn
from database.books import get_all_books

router = APIRouter()

@router.get('/books')
async def get_all():
    return get_all_books()

@router.get("/lookup/{isbn}")
async def get_book(
    isbn: str,
    user_id: int | None = Query(default=None, gt=0)
):

    try:
        book = await lookup_isbn(isbn, user_id)

        if not book:
            raise HTTPException(
                status_code=404,
                detail="Book not found"
            )

        return book

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except LookupError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except RuntimeError as error:
        raise HTTPException(
            status_code=502,
            detail=str(error)
        )