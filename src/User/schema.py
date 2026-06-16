from datetime import datetime

from sqlmodel import Field, SQLModel
from typing import Generic, TypeVar

from pydantic import BaseModel

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    code: int = 0
    message: str = "success"
    data: T | None = None

class BaseUser(SQLModel):
    id:int
    username:str
    name:str
    role:str
    status:int
    position:str
    department:str
    phone_number:str
    id_no:str
    address:str
    created_at: datetime


class UserPageData(BaseModel):
    list: list[BaseUser]
    total: int


class UserListResponse(SQLModel):
    code: int = 200
    message: str = "success"
    data: UserPageData | None = None


class UserCreate(SQLModel):
    username:str = Field(min_length=6, max_length=12)
    name:str = Field(max_length=20)
    password:str
    status:int
    role:str
    id_no:str = Field(max_length=18)
    phone_number:str
    position:str = Field(max_length=50)
    address:str = Field(max_length=100)
    department:str = Field(max_length=50)

class UserLogin(SQLModel):
    username:str
    password:str

class UserUpdate(SQLModel):
    name:str
    phone_number:str
    address:str
    status:int

class UserBlur(SQLModel):
    page: int = Field(default=1, ge=1)
    pageSize: int = Field(default=10, ge=1, le=100)
    name:str|None = None
    department:str|None = None


