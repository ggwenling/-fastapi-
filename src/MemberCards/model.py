from sqlmodel import Field, SQLModel,Column,Relationship
from sqlalchemy.dialects import postgresql as psql
from datetime import datetime
from decimal import Decimal




class MemberCards(SQLModel, table=True):
  __tablename__ = "member_cards"
  id:int = Field(sa_column=Column(
    psql.INTEGER,
    primary_key=True,
    default=None,
    autoincrement=True
  ))
  card_number:str = Field(nullable=False,unique=True,max_length=18)
  care_type:str = Field(nullable=False,max_length=5)
  issue_date:datetime = Field(sa_column=Column(
    psql.TIMESTAMP,
  
  ))
  holder_name:str = Field(nullable=False,max_length=4)
  holder_phone:str = Field(nullable=False,max_length=11,min_length=11)
  card_balance:Decimal = Field(default=0,ge=0,sa_column=Column(
    psql.NUMERIC(8,2),
    default=0
  ))
  valid_until:datetime =Field(sa_column=Column(
    psql.TIMESTAMP,
  ))
  #-- 可选：1正常 2过期 3冻结
  status:int = Field(default=1,ge=0,le=3)
  created_at:datetime = Field(sa_column=Column(
    psql.TIMESTAMP,
    default=datetime.now
  ))
  updated_at:datetime = Field(sa_column=Column(
    psql.TIMESTAMP,
    default=datetime.now
  ))
  member_transactions:list["MemberTransactions"] = Relationship(back_populates="member_cards",sa_relationship_kwargs={"lazy":"selectin"})