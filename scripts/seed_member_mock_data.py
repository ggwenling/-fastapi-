"""
Seed member_cards and member_transactions with data close to frontend mock.

Run:
    python scripts/seed_member_mock_data.py
"""

import asyncio
import sys
from datetime import datetime
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlmodel import select

from src.ChargeOrder.model import ChargeOrder
from src.ChargePile.model import ChargePile
from src.MemberCards.model import MemberCards
from src.MemberTransactions.model import MemberTransactions
from src.db.main import async_session

CARD_TYPES = ("普通卡", "VIP卡", "季卡")
TX_TYPES = ("充电扣款", "服务费扣款", "停车费扣款", "其他")
PAY_METHODS = ("微信", "支付宝", "储值卡")

MEMBER_CARDS = [
    ("MC20240001", "普通卡", "2023-06-15", "张伟", "17876554801", 2680.50, "2026-06-15"),
    ("MC20240002", "VIP卡", "2023-08-20", "李娜", "17876554802", 8650.00, "2027-08-20"),
    ("MC20240003", "季卡", "2024-01-10", "王强", "17876554803", 1520.30, "2025-04-10"),
    ("MC20240004", "普通卡", "2023-11-05", "赵敏", "17876554804", 3890.80, "2026-11-05"),
    ("MC20240005", "VIP卡", "2024-03-18", "刘洋", "17876554805", 9200.00, "2027-03-18"),
    ("MC20240006", "普通卡", "2023-09-22", "陈芳", "17876554806", 1765.20, "2026-09-22"),
    ("MC20240007", "季卡", "2024-05-08", "周杰", "17876554807", 980.00, "2025-08-08"),
    ("MC20240008", "VIP卡", "2023-12-30", "吴婷", "17876554808", 7560.40, "2027-12-30"),
    ("MC20240009", "普通卡", "2024-02-14", "郑凯", "17876554809", 2340.60, "2027-02-14"),
    ("MC20240010", "普通卡", "2023-07-07", "孙丽", "17876554810", 4120.00, "2026-07-07"),
    ("MC20240011", "VIP卡", "2024-04-25", "马超", "17876554811", 10880.90, "2027-04-25"),
    ("MC20240012", "季卡", "2023-10-16", "黄磊", "17876554812", 1320.75, "2025-01-16"),
    ("MC20240013", "普通卡", "2024-06-01", "林峰", "17876554813", 2890.00, "2027-06-01"),
    ("MC20240014", "普通卡", "2023-05-28", "何静", "17876554814", 1560.20, "2026-05-28"),
    ("MC20240015", "VIP卡", "2024-08-12", "高峰", "17876554815", 6780.00, "2027-08-12"),
    ("MC20240016", "普通卡", "2023-04-03", "罗敏", "17876554816", 3210.45, "2026-04-03"),
    ("MC20240017", "季卡", "2024-09-09", "梁晨", "17876554817", 890.30, "2025-12-09"),
    ("MC20240018", "VIP卡", "2023-02-20", "宋佳", "17876554818", 9450.60, "2027-02-20"),
    ("MC20240019", "普通卡", "2024-07-19", "唐磊", "17876554819", 2050.00, "2027-07-19"),
    ("MC20240020", "普通卡", "2023-08-08", "韩雪", "17876554820", 4780.80, "2026-08-08"),
]

TRANSACTIONS = [
    # card_number, date, amount, type
    ("MC20240001", "2024-02-18", 86.50, "充电扣款"),
    ("MC20240001", "2024-04-08", 12.00, "服务费扣款"),
    ("MC20240001", "2024-10-03", 8.00, "停车费扣款"),
    ("MC20240002", "2024-03-15", 220.00, "充电扣款"),
    ("MC20240002", "2024-06-20", 35.50, "服务费扣款"),
    ("MC20240002", "2024-10-15", 18.00, "停车费扣款"),
    ("MC20240002", "2024-11-02", 50.00, "其他"),
    ("MC20240003", "2024-02-18", 45.30, "充电扣款"),
    ("MC20240003", "2024-05-11", 10.00, "服务费扣款"),
    ("MC20240004", "2024-04-08", 66.80, "充电扣款"),
    ("MC20240004", "2024-08-19", 15.00, "停车费扣款"),
    ("MC20240005", "2024-01-22", 310.00, "充电扣款"),
    ("MC20240005", "2024-07-07", 28.00, "服务费扣款"),
    ("MC20240005", "2024-10-03", 20.00, "停车费扣款"),
    ("MC20240006", "2024-03-28", 58.20, "充电扣款"),
    ("MC20240006", "2024-09-14", 9.50, "其他"),
    ("MC20240007", "2024-06-05", 39.00, "充电扣款"),
    ("MC20240007", "2024-10-15", 11.00, "服务费扣款"),
    ("MC20240008", "2024-02-18", 188.00, "充电扣款"),
    ("MC20240008", "2024-05-30", 42.00, "服务费扣款"),
    ("MC20240008", "2024-08-08", 16.00, "停车费扣款"),
    ("MC20240009", "2024-04-08", 72.40, "充电扣款"),
    ("MC20240009", "2024-10-03", 13.50, "服务费扣款"),
    ("MC20240010", "2024-07-21", 95.60, "充电扣款"),
    ("MC20240010", "2024-10-15", 22.00, "停车费扣款"),
    ("MC20240011", "2024-03-03", 256.00, "充电扣款"),
    ("MC20240011", "2024-06-18", 30.00, "服务费扣款"),
    ("MC20240011", "2024-09-25", 19.00, "停车费扣款"),
    ("MC20240011", "2024-11-11", 80.00, "其他"),
    ("MC20240012", "2024-02-18", 41.20, "充电扣款"),
    ("MC20240012", "2024-08-30", 10.00, "服务费扣款"),
    ("MC20240013", "2024-05-16", 63.70, "充电扣款"),
    ("MC20240013", "2024-10-03", 14.00, "停车费扣款"),
    ("MC20240014", "2024-04-08", 55.00, "充电扣款"),
    ("MC20240014", "2024-10-15", 8.50, "其他"),
    ("MC20240015", "2024-03-22", 198.00, "充电扣款"),
    ("MC20240015", "2024-07-11", 26.00, "服务费扣款"),
    ("MC20240015", "2024-10-03", 17.00, "停车费扣款"),
    ("MC20240016", "2024-06-09", 74.30, "充电扣款"),
    ("MC20240016", "2024-09-01", 12.00, "服务费扣款"),
    ("MC20240017", "2024-02-18", 36.50, "充电扣款"),
    ("MC20240017", "2024-10-15", 9.00, "停车费扣款"),
    ("MC20240018", "2024-04-08", 285.00, "充电扣款"),
    ("MC20240018", "2024-08-22", 38.00, "服务费扣款"),
    ("MC20240018", "2024-10-03", 21.00, "停车费扣款"),
    ("MC20240019", "2024-05-27", 68.90, "充电扣款"),
    ("MC20240019", "2024-10-15", 11.50, "其他"),
    ("MC20240020", "2024-03-10", 102.00, "充电扣款"),
    ("MC20240020", "2024-07-29", 24.00, "服务费扣款"),
    ("MC20240020", "2024-10-03", 15.00, "停车费扣款"),
]


def parse_dt(value: str) -> datetime:
    return datetime.strptime(value, "%Y-%m-%d")


async def ensure_orders(session, count: int) -> list[str]:
    existing = list((await session.exec(select(ChargeOrder.order_id))).all())
    if len(existing) >= count:
        return existing[:count]

    piles = list((await session.exec(select(ChargePile).limit(count))).all())
    if not piles:
        raise RuntimeError("charge_piles 表无数据，请先导入充电站和充电桩数据")

    order_ids = list(existing)
    start_index = len(existing) + 1
    for i in range(start_index, count + 1):
        pile = piles[(i - 1) % len(piles)]
        order_id = f"ORD2024{i:04d}"
        if order_id in order_ids:
            continue
        session.add(
            ChargeOrder(
                order_id=order_id,
                station_id=pile.station_id,
                pile_id=pile.pile_code,
                start_time=datetime(2024, 2, 18, 8, 0, 0),
                end_time=datetime(2024, 2, 18, 9, 10, 0),
                total_amount=Decimal("66.5"),
                pay_method=PAY_METHODS[i % len(PAY_METHODS)],
                status=3,
                electricity_kwh=Decimal("12.5"),
                service_fee=Decimal("5.0"),
                parking_fee=Decimal("2.0"),
            )
        )
        order_ids.append(order_id)

    await session.commit()
    return order_ids[:count]


async def seed():
    now = datetime(2026, 6, 15, 12, 0, 0)
    async with async_session() as session:
        existing_cards = (await session.exec(select(MemberCards.card_number))).all()
        if existing_cards:
            print(f"member_cards 已有 {len(existing_cards)} 条数据，跳过插入")
            return

        order_ids = await ensure_orders(session, len(TRANSACTIONS))

        for card_number, care_type, issue_date, holder_name, holder_phone, balance, valid_until in MEMBER_CARDS:
            session.add(
                MemberCards(
                    card_number=card_number,
                    care_type=care_type,
                    issue_date=parse_dt(issue_date),
                    holder_name=holder_name,
                    holder_phone=holder_phone,
                    card_balance=Decimal(str(balance)),
                    valid_until=parse_dt(valid_until),
                    status=1,
                    created_at=now,
                    updated_at=now,
                )
            )

        await session.commit()

        for index, (card_number, tx_date, amount, tx_type) in enumerate(TRANSACTIONS):
            session.add(
                MemberTransactions(
                    card_number=card_number,
                    transaction_data=parse_dt(tx_date),
                    transaction_amount=Decimal(str(amount)),
                    transaction_type=tx_type,
                    order_id=order_ids[index],
                    created_at=now,
                )
            )

        await session.commit()
        print(f"已插入会员卡 {len(MEMBER_CARDS)} 条，消费记录 {len(TRANSACTIONS)} 条")


if __name__ == "__main__":
    asyncio.run(seed())
