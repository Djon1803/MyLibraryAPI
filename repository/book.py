from sqlalchemy import select, delete, update, or_
from sqlalchemy.ext.asyncio import AsyncSession
from models.books import BooksModel
from schemas.book import SBookAdd, SBookUpdate, SBookPatch


class BookRepository:

    @classmethod
    async def get_one(cls, session: AsyncSession, rec_id: int) -> BooksModel | None:
        query = select(BooksModel).where(BooksModel.id == rec_id)
        result = await session.execute(query)
        book = result.scalars().first()
        return book

    @classmethod
    async def get_all(
        cls,
        session: AsyncSession,
        keyword: str | None = None,
    ) -> list[BooksModel]:
        query = None
        if keyword is None:
            query = select(BooksModel)
        else:
            search_pattern = f"%{keyword}%"
            query = select(BooksModel).where(
                or_(
                    BooksModel.title.ilike(search_pattern),
                    BooksModel.author.ilike(search_pattern),
                )
            )
        result = await session.execute(query)
        books_models = result.scalars().all()
        return books_models

    @classmethod
    async def delete(cls, session: AsyncSession, rec_id: int):
        stmt = delete(BooksModel).where(BooksModel.id == rec_id)
        await session.execute(stmt)
        await session.commit()

    @classmethod
    async def add_one(cls, data: SBookAdd, session: AsyncSession) -> BooksModel:
        book = BooksModel(**data.model_dump())
        session.add(book)
        await session.commit()
        await session.refresh(book)
        return book

    @classmethod
    async def update(
        cls,
        session: AsyncSession,
        rec_id: int,
        update_data: SBookUpdate,
        data: BooksModel,
    ) -> BooksModel:
        stmt = (
            update(BooksModel)
            .where(BooksModel.id == rec_id)
            .values(**update_data.model_dump())
        )
        await session.execute(stmt)
        await session.commit()
        await session.refresh(data)
        return data

    @classmethod
    async def patch(
        cls,
        session: AsyncSession,
        rec_id: int,
        update_data: SBookPatch,
        data: BooksModel,
    ) -> BooksModel:
        stmt = (
            update(BooksModel)
            .where(BooksModel.id == rec_id)
            .values(**update_data.model_dump(exclude_unset=True))
        )
        await session.execute(stmt)
        await session.commit()
        await session.refresh(data)
        return data
