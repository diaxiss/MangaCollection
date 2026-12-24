
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from database.users import create_user, get_user, add_book_to_user, remove_book_from_user, get_user_collection

router = APIRouter()


class UserCreate(BaseModel):
    name: str

class UserIDRequest(BaseModel):
    user_id: int


@router.post("/users")
def register_user(data: UserCreate):

    try:
        user_id = create_user(data.name.strip())

        return {
            "id": user_id,
            "name": data.name.strip()
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Could not create user"
        ) from error

@router.post('/user/collection')
def get_collection(request: UserIDRequest):
    try:
        return get_user_collection(user_id = request.user_id)
    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        ) from error

@router.get("/users/{user_id}")
def read_user(user_id: int):

    user = get_user(user_id)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user

@router.post("/users/isbn/{isbn}")
def register_book(isbn: str, request: UserIDRequest):
    try:
        add_book_to_user(user_id = request.user_id, isbn = isbn)
    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        ) from error

@router.delete('/users/isbn/{isbn}')
def unregister_book(isbn:str, request: UserIDRequest):
    try:
        remove_book_from_user(user_id = request.user_id, isbn = isbn)
    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        ) from error