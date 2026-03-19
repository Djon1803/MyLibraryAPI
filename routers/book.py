from fastapi import APIRouter, status, HTTPException
from schemas.book import SBook, SBookAdd, SBookUpdate, SBookPatch
from database import SessionDep
from models.books import BooksModel
from repository.book import BookRepository

router = APIRouter(prefix="/books", tags=["Книги"])


@router.get("", status_code=status.HTTP_200_OK)
async def get_books(
    session: SessionDep,
    limit: int = 10,
    offset: int = 0,
    keyword: str | None = None,
):
    books = await BookRepository.get_all(session=session, keyword=keyword)
    return books[offset:limit]


@router.get("/{book_id}", status_code=status.HTTP_200_OK)
async def get_book(
    book_id: int,
    session: SessionDep,
) -> SBook:
    book = await BookRepository.get_one(session, book_id)
    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Книга не найдена",
        )
    return book


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_book(
    book: SBookAdd,
    session: SessionDep,
) -> SBook:
    new_book = await BookRepository.add_one(book, session)
    return new_book


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(
    book_id: int,
    session: SessionDep,
):
    book = await BookRepository.get_one(session, book_id)
    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Книга не найдена",
        )
    await BookRepository.delete(session, book_id)


@router.put("/{book_id}", status_code=status.HTTP_200_OK)
async def update_book(
    book_id: int,
    update_book: SBookUpdate,
    session: SessionDep,
) -> SBook:
    book = await BookRepository.get_one(session, book_id)
    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Книга не найдена"
        )

    book = await BookRepository.update(session, book_id, update_book, book)
    return book


@router.patch("/{book_id}", status_code=status.HTTP_200_OK)
async def patch_book(
    book_id: int,
    update_book: SBookPatch,
    session: SessionDep,
) -> SBook:
    book = await BookRepository.get_one(session, book_id)
    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Книга не найдена"
        )

    book = await BookRepository.patch(session, book_id, update_book, book)
    return book
