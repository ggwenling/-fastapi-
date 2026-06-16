from sqlmodel import SQLModel, Field, Column
from sqlalchemy import UniqueConstraint
from sqlalchemy.dialects import postgresql as psql

from datetime import datetime


class ChargePile(SQLModel, table=True):
    __tablename__ = "charge_piles"
    __table_args__ = (
        UniqueConstraint(
            "station_id",
            "pile_code",
            name="uq_charge_piles_station_id_pile_code"
        ),
    )

    id: int | None = Field(sa_column=Column(
        psql.INTEGER,
        primary_key=True,
        autoincrement=True,
        default=None
    ))
    pile_code: str
    station_id: str = Field(
        foreign_key="charge station.station_id",
        default=None
    )
    voltage: float = Field(
        ge=0, le=1000
    )
    current_value: float = Field(
        ge=0, le=1000
    )
    power: float = Field(
        ge=0, le=1000
    )
    temperature: float = Field(
        ge=0, le=100
    )
    status: int = Field(
        default=1,
    )
    percent: int = Field(
        ge=0, le=100
    )
    updated_at: datetime = Field(
        sa_column=Column(
            psql.TIMESTAMP,
            default=datetime.now,
            onupdate=datetime.now
        )
    )
    created_at: datetime = Field(
        sa_column=Column(
            psql.TIMESTAMP,
            default=datetime.now
        )
    )
