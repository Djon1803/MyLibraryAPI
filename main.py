import uvicorn
from fastapi import FastAPI
from routers.book import router as books_router
from contextlib import asynccontextmanager
from database import engine, Model


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Model.metadata.create_all)
    print("База данных готова к работе")
    yield
    print("Выключение сервера")


app = FastAPI(
    title="My Library API",
    description="Домашняя библиотека на FastAPI",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(router=books_router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000)
