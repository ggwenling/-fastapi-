import select
from sqlmodel.ext.asyncio.session import AsyncSession
from .schema import RenvenueList
from .model import ChargeRevenue
from src.ChargeStation.model import ChargeStation
from sqlmodel import select, desc
class ChargeRevenueService:
  async def get_charge_revenue_list(self,name:str|None,session:AsyncSession) -> list[RenvenueList]: 
    renvenue_list = select(ChargeRevenue,ChargeStation).join(ChargeStation,ChargeRevenue.station_id == ChargeStation.station_id).order_by(desc(ChargeRevenue.id))
    if name is not None:
      renvenue_list = renvenue_list.where(ChargeStation.name.ilike(f"%{name}%"))
    result = await session.exec(renvenue_list)
    rows = result.all()
    data = []
    for revenue, station in rows:
      if revenue and station:
        data.append(
        RenvenueList(
            station_id=station.station_id,
            name=station.name,
            city=station.city,
            statetion=str(revenue.statetion) if revenue.statetion else "",
            electricity_amount=revenue.electricity_amount,
            parking_fee_amount=revenue.parking_fee_amount,
            service_fee_amount=revenue.service_fee_amount,
            member_amount=revenue.member_amount,
            day_percent=revenue.day_percent,
            month_amount=revenue.month_amount,
            month_percent=str(revenue.month_percent),
            conut=station.fast_count + station.slow_count,
        )
    )
    return list[RenvenueList](data)

    
