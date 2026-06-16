from sqlmodel import SQLModel
from typing import Generic, TypeVar

from pydantic import BaseModel

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    code: int = 0
    message: str = "success"
    data: T | None = None





class StationCreate(SQLModel):
    station_id: str
    name: str
    fast_count:int
    slow_count:int
    city:str
    status:int
    charging_count: int
    fault_count: int
    manager_name:str
    manager_phone:str

class StationBlur(SQLModel):
    station_id: str|None = None
    name: str|None = None
    status:int = 1

class StationUpdate(SQLModel):
    name: str|None = None
    fast_count:int|None = None
    slow_count:int|None = None
    city:str|None = None
    manager_name:str|None = None
    manager_phone:str|None = None



class StationRadio(SQLModel):
    station_id:str
    name:str