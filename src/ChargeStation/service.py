from sqlmodel.ext.asyncio.session import AsyncSession
from .schema import StationCreate,StationBlur,StationUpdate,StationRadio
from.model import ChargeStation
from sqlmodel import select, desc

from .exception import station_exist,not_fount

class ChargeStationService:
    async def create_station(self,data:StationCreate,session:AsyncSession) ->ChargeStation:
        station_id = data.station_id
        result = await self.get_station_by_station_id(station_id,session)
        if result is not None:
            return station_exist()
        else:
            new_station = ChargeStation(
                **data.model_dump()
            )
            session.add(new_station)
            await session.commit()
            await session.refresh(new_station)
            return new_station

    async def get_station_by_station_id(self,station_id:str,session:AsyncSession) -> ChargeStation|None:
        statement = select(ChargeStation).where(ChargeStation.station_id==station_id)
        result = await session.exec(statement)
        return result.first()

    async def get_all_stations(self,data:StationBlur,session:AsyncSession) ->list[ChargeStation]:
        statement = select(ChargeStation).order_by(desc(ChargeStation.id))
        #id和status共同查询
        if data.station_id and data.status:
            if data.status == 1:
                statement = statement.where(ChargeStation.station_id.ilike(f"%{data.station_id}%"))
            else:
                statement = statement.where(
                    ChargeStation.status == data.status , ChargeStation.station_id.ilike(f"%{data.station_id}%"))
            result = await session.exec(statement)
            return  list(result.all())

        if data.name and data.status:
            if data.status == 1:
                statement = statement.where(ChargeStation.name.ilike(f"%{data.name}%"))
            else:
                statement = statement.where(
                    ChargeStation.status == data.status , ChargeStation.name.ilike(f"%{data.name}%"))
            result = await session.exec(statement)
            return list(result.all())

        if data.status:
            if data.status != 1:
                statement = statement.where(ChargeStation.status == data.status)


        result = await session.exec(statement)
        return list(result)

    async def update_station(self,station_id:str,data:StationUpdate,session:AsyncSession) :
        update_data = data.model_dump()
        station = await self.get_station_by_station_id(station_id,session)
        if station is None:
            return not_fount("Station not found")
        for key, value in update_data.items():
            setattr(station, key, value)
        await session.commit()
        return station

    async def delete_station(self,station_id:str,session:AsyncSession) :
        station = await self.get_station_by_station_id(station_id,session)
        if station is None:
            return not_fount("Station not found")
        await session.delete(station)
        await session.commit()
        return None


    async def get_station_radio(self,session:AsyncSession)->list[StationRadio]:
        statement = select(ChargeStation).order_by(desc(ChargeStation.id))
        result = await session.exec(statement)
        return list[StationRadio](result.all())









