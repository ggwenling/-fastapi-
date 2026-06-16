import asyncio
import json

import httpx
from sqlmodel import select

from src.ChargeOrder.model import ChargeOrder
from src.ChargeOrder.service import ChargeOrderService
from src.ChargeOrder.schema import OrderBlur
from src.User.model import User
from src.User.utils import create_access_token
from src.db.main import async_session


def split_datetime(value: str | None):
    if not value:
        return {"date": "", "time": ""}
    normalized = value.replace("T", " ")
    date, _, time = normalized.partition(" ")
    return {"date": date, "time": time}


def order_to_row(data: dict):
    start = split_datetime(data.get("start_time"))
    end = split_datetime(data.get("end_time"))
    return {
        "orderNo": data["order_id"],
        "equipmentNo": data["pile_id"],
        "name": data["name"],
        "date": start["date"],
        "startTime": start["time"],
        "endTime": end["time"],
        "money": float(data["total_amount"]),
        "pay": data["pay_method"],
        "status": data["status"],
    }


async def service_check():
    service = ChargeOrderService()
    async with async_session() as session:
        rows = await service.get_order_list(OrderBlur(), session)
        print(f"[service] list count={len(rows)}")
        if rows:
            first = rows[0]
            print(f"[service] first order_id={first.order_id} name={first.name} pile={first.pile_id}")
            detail = await service.get_order_detail(first.order_id, session)
            print(f"[service] detail order_id={detail.order_id if detail else None} city={detail.city if detail else None}")


async def api_check():
    async with async_session() as session:
        user = (await session.exec(select(User))).first()
        order = (await session.exec(select(ChargeOrder))).first()
    if not user or not order:
        print("[api] missing user or order")
        return

    token = create_access_token({"username": user.username, "id": user.id, "role": user.role})
    headers = {"Authorization": f"Bearer {token}"}

    async with httpx.AsyncClient(base_url="http://127.0.0.1:8000", timeout=30) as client:
        list_res = await client.post(
            "/charge/orders/list",
            headers=headers,
            json={
                "order_id": None,
                "status": 0,
                "pile_code": None,
                "name": None,
                "start_time": None,
                "end_time": None,
            },
        )
        print(f"[api] list status={list_res.status_code}")
        list_body = list_res.json()
        data = list_body.get("data") or []
        print(f"[api] list count={len(data)} code={list_body.get('code')} message={list_body.get('message')}")
        if data:
            mapped = order_to_row(data[0])
            print("[api] first mapped row:", json.dumps(mapped, ensure_ascii=False))
            print("[api] has station name:", bool(mapped.get("name")))

        detail_res = await client.get(f"/charge/orders/{order.order_id}", headers=headers)
        print(f"[api] detail status={detail_res.status_code}")
        detail_body = detail_res.json()
        detail = detail_body.get("data")
        if detail:
            print(
                "[api] detail:",
                json.dumps(
                    {
                        "order_id": detail.get("order_id"),
                        "name": detail.get("name"),
                        "pile_type": detail.get("pile_type"),
                        "total_amount": str(detail.get("total_amount")),
                    },
                    ensure_ascii=False,
                ),
            )


async def main():
    await service_check()
    await api_check()


if __name__ == "__main__":
    asyncio.run(main())
