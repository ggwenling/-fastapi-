from sqlmodel import select, desc, func
from sqlmodel.ext.asyncio.session import AsyncSession
from .model import MemberCards
from .schema import MemberBlur

class MemberCardService:
  async def get_member_list(self,data:MemberBlur,session:AsyncSession) :
    
    statement = select(MemberCards).order_by(desc(MemberCards.id))
    if data.card_number:
      statement = statement.where(MemberCards.card_number.ilike(f"%{data.card_number}%"))
    if data.holder_name:
      statement = statement.where(MemberCards.holder_name.ilike(f"%{data.holder_name}%"))
    if data.holder_phone:
      statement = statement.where(MemberCards.holder_phone.ilike(f"%{data.holder_phone}%"))

    
    #查总数
    count_statement = select(func.count()).select_from(statement.subquery())
    total = int((await session.exec(count_statement)).one())
    offset = (data.page - 1) * data.pageSize
    page_statement = statement.offset(offset).limit(data.pageSize)
    rows = (await session.exec(page_statement)).all()
    list_data = []
    for card in rows:
      list_data.append({
        **card.model_dump(),
        "member_transactions": [
          tx.model_dump() for tx in card.member_transactions
        ],
      })

    return {
      "list": list_data,
      "total": total
    }





