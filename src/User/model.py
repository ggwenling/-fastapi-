from datetime import datetime

from sqlmodel import Field,SQLModel,Column
from sqlalchemy.dialects import postgresql as psql
class User(SQLModel, table=True):
    __tablename__ = "users"
    id:int = Field(sa_column=Column(
        psql.INTEGER,
        primary_key=True,
        default=None,
        autoincrement=True
    ))
    username:str = Field(nullable=False,max_length=12,min_length=6)
    name:str = Field(nullable=False, max_length=20)
    status:int = Field(default=0,ge=0,le=1)
    password_hash:str
    role:str = Field(default='user')
    phone_number:str = Field(nullable=False,max_length=11,min_length=11)
    id_no: str = Field(nullable=False, max_length=18)
    position:str = Field(nullable=False, max_length=50)
    address:str = Field(nullable=False, max_length=100)
    department:str = Field(nullable=False, max_length=50)
    created_at:datetime = Field(
        sa_column=Column(
        psql.TIMESTAMP,
        default=datetime.now,

        )
    )
    updated_at:datetime = Field(
        sa_column=Column(
            psql.TIMESTAMP,
            default=datetime.now,
        )
    )
