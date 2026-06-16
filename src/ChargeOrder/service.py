from datetime import datetime
from sqlmodel.ext.asyncio.session import AsyncSession
from .schema import OrderBlur, OrderList, OrderDetail
from .model import ChargeOrder
from src.ChargeStation.model import ChargeStation
from src.ChargePile.model import ChargePile
from sqlmodel import select, desc

class ChargeOrderService:
  async def get_order_list(self, data: OrderBlur, session: AsyncSession) -> list[OrderList]:
    order_list = (
      select(ChargeOrder, ChargeStation, ChargePile)
      .join(ChargeStation, ChargeOrder.station_id == ChargeStation.station_id)
      .join(
        ChargePile,
        (ChargeOrder.pile_id == ChargePile.pile_code)
        & (ChargeOrder.station_id == ChargePile.station_id),
      )
      .order_by(desc(ChargeOrder.id))
    )
    if data.order_id:
      order_list = order_list.where(ChargeOrder.order_id.ilike(f"%{data.order_id}%"))
    if data.status != 0:
      order_list = order_list.where(ChargeOrder.status == data.status)
    if data.pile_code:
      order_list = order_list.where(ChargeOrder.pile_id.ilike(f"%{data.pile_code}%"))
    if data.name:
      order_list = order_list.where(ChargeStation.name.ilike(f"%{data.name}%"))
    if data.start_time:
      order_list = order_list.where(ChargeOrder.start_time >= datetime.fromisoformat(data.start_time))
    if data.end_time:
      order_list = order_list.where(ChargeOrder.end_time <= datetime.fromisoformat(data.end_time))
    result = await session.exec(order_list)
    rows = result.all()
    data_list = []
    for order, station, pile in rows:
      if order and station and pile:
        data_list.append(
          OrderList(
            order_id=order.order_id,
            station_id=station.station_id,
            name=station.name,
            city=station.city,
            pile_id=order.pile_id,
            start_time=str(order.start_time) if order.start_time else "",
            end_time=str(order.end_time) if order.end_time else "",
            total_amount=order.total_amount,
            pay_method=order.pay_method,
            status=order.status,
            electricity_kwh=order.electricity_kwh,
            service_fee=order.service_fee,
            parking_fee=order.parking_fee,
            remark=order.remark,
            manager_name=station.manager_name,
            manager_phone=station.manager_phone,
          )
        )
    return data_list

  async def get_order_detail(self, order_id: str, session: AsyncSession) -> OrderDetail | None:
    statement = (
      select(ChargeOrder, ChargeStation, ChargePile)
      .join(ChargeStation, ChargeOrder.station_id == ChargeStation.station_id)
      .join(
        ChargePile,
        (ChargeOrder.pile_id == ChargePile.pile_code)
        & (ChargeOrder.station_id == ChargePile.station_id),
      )
      .where(ChargeOrder.order_id == order_id)
    )
    result = await session.exec(statement)
    row = result.first()
    if not row:
      return None
    order, station, pile = row
    charging_duration = ""
    if order.start_time and order.end_time:
      duration = order.end_time - order.start_time
      hours = duration.total_seconds() // 3600
      minutes = (duration.total_seconds() % 3600) // 60
      if hours > 0:
        charging_duration = f"{int(hours)}小时"
      if minutes > 0:
        charging_duration += f"{int(minutes)}分钟"
    pile_type = "充电桩(快充)" if pile.power >= 60 else "充电桩(慢充)"
    electricity_fee = order.total_amount - order.service_fee - order.parking_fee
    return OrderDetail(
      order_id=order.order_id,
      order_date=str(order.start_time.date()) if order.start_time else "",
      station_id=station.station_id,
      name=station.name,
      city=station.city,
      pile_id=order.pile_id,
      pile_type=pile_type,
      start_time=str(order.start_time) if order.start_time else "",
      end_time=str(order.end_time) if order.end_time else "",
      charging_duration=charging_duration or "暂无",
      total_amount=order.total_amount,
      pay_method=order.pay_method,
      status=order.status,
      electricity_kwh=order.electricity_kwh,
      electricity_fee=electricity_fee,
      service_fee=order.service_fee,
      parking_fee=order.parking_fee,
      remark=order.remark,
      manager_name=station.manager_name,
      manager_phone=station.manager_phone,
    )
