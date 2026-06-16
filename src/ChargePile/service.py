from sqlmodel.ext.asyncio.session import AsyncSession

from .model import ChargePile
from sqlmodel import select, desc
from .schema import PileBlur

class ChargePileService:
    async def get_pile_by_pile_code(self, pile_code: str,session:AsyncSession):
        statement = select(ChargePile).where(ChargePile.pile_code == pile_code)
        result = await session.exec(statement)
        return result.first()



    async def get_pile_list(self, data: PileBlur, session: AsyncSession) -> list[ChargePile]:
        statement = select(ChargePile).order_by(desc(ChargePile.id))
        if data.station_id:
            statement = statement.where(ChargePile.station_id.ilike(f"%{data.station_id}%"))
        if data.status != 0:
            statement = statement.where(ChargePile.status == data.status)
        result = await session.exec(statement)
        return list[ChargePile](result.all())

             

        
     


             

