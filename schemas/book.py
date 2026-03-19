from pydantic import BaseModel, Field, ConfigDict


class SBookBase(BaseModel):
    title: str = Field(..., min_length=5, max_length=200)
    author: str = Field(..., min_length=5, max_length=200)
    year: int | None
    pages: int | None
    is_read: bool = False


class SBookAdd(SBookBase):
    pass


class SBookUpdate(SBookBase):
    pass


class SBookPatch(SBookBase):
    title: str | None = None
    author: str | None = None
    year: int | None = None
    pages: int | None = None
    is_read: bool | None = None


class SBook(SBookBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
