from typing import Generic, TypeVar
from sqlmodel import SQLModel
from pydantic import BaseModel

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    code: int = 0
    message: str = "success"
    data: T | None = None


class PileBlur(SQLModel):
    station_id:str|None =None
    status:int = 0
