from sqlmodel import SQLModel
from pydantic import BaseModel
from typing import Generic, TypeVar


from decimal import Decimal
T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    code: int = 0
    message: str = "success"
    data: T | None = None


class OrderBlur(SQLModel):
  order_id:str|None = None
  status:int = 0
  pile_code:str|None = None
  name:str|None = None
  start_time:str|None = None
  end_time:str|None = None

class OrderList(SQLModel):
  order_id:str
  station_id:str
  name:str
  city:str
  pile_id:str
  start_time:str|None
  end_time:str|None
  total_amount:Decimal
  pay_method:str
  status:int
  electricity_kwh:Decimal
  service_fee:Decimal
  parking_fee:Decimal
  remark:str|None
  manager_name:str
  manager_phone:str

class OrderDetail(SQLModel):
  order_id:str
  order_date:str
  station_id:str
  name:str
  city:str
  pile_id:str
  pile_type:str
  start_time:str|None
  end_time:str|None
  charging_duration:str
  total_amount:Decimal
  pay_method:str
  status:int
  electricity_kwh:Decimal
  electricity_fee:Decimal
  service_fee:Decimal
  parking_fee:Decimal
  remark:str|None
  manager_name:str
  manager_phone:str
