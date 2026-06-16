from sqlmodel import SQLModel,Field,Column,Numeric
from datetime import datetime
from decimal import Decimal
from sqlalchemy import ForeignKeyConstraint
from sqlalchemy.dialects import postgresql as psql
class ChargeOrder(SQLModel, table=True):
  __tablename__ = "charge_orders"
  __table_args__ = (
    ForeignKeyConstraint(
      ["station_id", "pile_id"],
      ["charge_piles.station_id", "charge_piles.pile_code"],
      name="fk_charge_orders_station_pile",
    ),
  )
  id:int = Field(sa_column=Column(
    psql.INTEGER,
    primary_key=True,
    default=None,
    autoincrement=True
  ))
  order_id:str = Field(nullable=False,unique=True)
  station_id:str = Field(nullable=False,foreign_key="charge station.station_id")
  pile_id:str = Field(nullable=False)
  start_time:datetime = Field(
    sa_column=Column(
      psql.TIMESTAMP,
      default=None
    )
  )
  end_time:datetime|None = Field(
    sa_column=Column(
      psql.TIMESTAMP,
    )
  )
  total_amount:Decimal =Field(default=0,ge=0,sa_column=Column(
    Numeric(4,1),
    default=0
  ))
  #2进行中，3已完成，4异常
  pay_method:str =Field(nullable=False,max_length=10)
  status:int = Field(default=0,ge=0,le=4,nullable=False)
  #电费
  electricity_kwh:Decimal =Field(default=0,ge=0,sa_column=Column(
    Numeric(4,1),
    default=0
  ))
  service_fee:Decimal =Field(default=0,ge=0,sa_column=Column(
    Numeric(4,1),
    default=0
  ))
  parking_fee:Decimal =Field(default=0,ge=0,sa_column=Column(
    Numeric(4,1),
    default=0
  ))
  remark:str|None =Field(nullable=True,max_length=100)
  created_at:datetime =Field(
    sa_column=Column(
      psql.TIMESTAMP,
      default=datetime.now
    )
  )
  updated_at:datetime =Field(
    sa_column=Column(
      psql.TIMESTAMP,
      default=datetime.now,
      onupdate=datetime.now
    )
  )
  


  

 