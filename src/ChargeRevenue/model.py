from sqlmodel import DECIMAL, Numeric, SQLModel, Field, Column
from datetime import datetime
from sqlalchemy.dialects import postgresql as psql
from decimal import Decimal
class ChargeRevenue(SQLModel, table=True):
    __tablename__ = "charge_revenue"
    id:int =Field(sa_column=Column(
        psql.INTEGER,
        primary_key=True,
        default=None,
        autoincrement=True
    ))
    station_id:str = Field(foreign_key="charge station.station_id",nullable=False)
    statetion:datetime = Field(
      sa_column=Column(
        psql.TIMESTAMP,
        default=None
      )
    )
    electricity_amount:Decimal = Field(default=0,ge=0,sa_column=Column(
      Numeric(8,2),nullable=False,
      default=0
    ))
    parking_fee_amount:Decimal = Field(default=0,ge=0,sa_column=Column(
      Numeric(8,2),
      default=0
    ))
    service_fee_amount:Decimal = Field(default=0,ge=0,sa_column=Column(
      Numeric(8,2),
      default=0
    ))
    member_amount:Decimal = Field(default=0,ge=0,sa_column=Column(
      Numeric(8,2),
      default=0
    ))
    day_percent:Decimal = Field(default=0,ge=-100,le=100,sa_column=Column(
      Numeric(4,2),
      default=0
    ))
    month_amount:int = Field(default=0,ge=0,sa_column=Column(
      psql.INTEGER,
      default=0
    ))
    month_percent:Decimal = Field(default=0,ge=-100,le=100,sa_column=Column(
      Numeric(4,2),
      default=0
    ))
    created_at:datetime = Field(
      sa_column=Column(
        psql.TIMESTAMP,
        default=datetime.now
      )
    )

    updated_at:datetime = Field(
      sa_column=Column(
        psql.TIMESTAMP,
        default=datetime.now,
        onupdate=datetime.now
      )
    )