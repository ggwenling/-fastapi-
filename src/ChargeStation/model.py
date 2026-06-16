from sqlmodel import SQLModel,Field,Column
from sqlalchemy.dialects import postgresql as psql

from datetime import datetime

class ChargeStation(SQLModel,table=True):
    __tablename__="charge station"
    id:int = Field(sa_column=Column(
        psql.INTEGER,
        primary_key=True,
        default=None,
        autoincrement = True
    ))
    station_id:str = Field(nullable=False,unique=True)
    name:str = Field(nullable=False,max_length=50)
    city:str = Field(nullable=False,max_length=20)
    fast_count:int = Field(default=0)
    slow_count:int = Field(default=0)
    status:int = Field(nullable=False,default=3)
    charging_count:int  = Field(default=0)
    fault_count:int = Field(default=0)
    manager_name:str = Field(nullable=False,max_length=5)
    manager_phone:str = Field(nullable=False,max_length=11,min_length=11)
    created_at:datetime =Field(sa_column=Column(
        psql.TIMESTAMP,
        default=datetime.now
    ))
    updated_at:datetime =Field(sa_column=Column(
        psql.TIMESTAMP,
        default=datetime.now
    ))


