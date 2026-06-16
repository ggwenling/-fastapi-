from sqlmodel import SQLModel

from decimal import Decimal

from typing import Generic, TypeVar

from pydantic import BaseModel

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    code: int = 0
    message: str = "success"
    data: T | None = None



class RenvenueList(SQLModel):
    station_id:str
    name:str 
    city:str
    statetion:str
    electricity_amount:Decimal 
    parking_fee_amount:Decimal 
    service_fee_amount:Decimal 
    member_amount:Decimal 
    day_percent:Decimal 
    month_amount:int 
    month_percent:str
    conut:Decimal
    
class RevenueBlur(SQLModel):
    name: str | None = None  

   
