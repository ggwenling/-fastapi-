from typing import Optional
from sqlmodel import Field, SQLModel,Column,Relationship

from sqlalchemy.dialects import postgresql as psql
from decimal import Decimal
from datetime import datetime





class MemberTransactions(SQLModel, table=True):
  __tablename__ = "member_transactions"
  id:int = Field(sa_column=Column(
    psql.INTEGER,
    primary_key=True,
    default=None,
    autoincrement=True
  ))
  card_number:str = Field(nullable=False,foreign_key="member_cards.card_number")
  transaction_data:datetime = Field(sa_column=Column(
    psql.TIMESTAMP,
    
  ))
  transaction_amount:Decimal = Field(default=0,ge=0,sa_column=Column(
    psql.NUMERIC(8,2),
    default=0
  ))
  transaction_type:str = Field(nullable=False,max_length=10)
  order_id:str = Field(nullable=False,foreign_key="charge_orders.order_id")
  created_at:datetime = Field(sa_column=Column(
    psql.TIMESTAMP,
    default=datetime.now
  ))
  member_cards:Optional["MemberCards"] = Relationship(back_populates="member_transactions",sa_relationship_kwargs={"lazy":"selectin"})
  
