from sqlmodel import SQLModel,Field
from pydantic import BaseModel

from typing import Generic, TypeVar


T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    code: int = 0
    message: str = "success"
    data: T | None = None



class PageParams(SQLModel):
    page: int = Field(default=1, ge=1)
    pageSize: int = Field(default=10, ge=1, le=100)

class MemberBlur(PageParams):
  card_number:str|None = None
  holder_name:str|None = None
  holder_phone:str|None = None


class PageResult(BaseModel):
    list: list
    total: int  
  



  
  
  
  