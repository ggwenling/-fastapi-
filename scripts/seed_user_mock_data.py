"""
Seed users table with diverse mock user records (role='user').

Run:
    PYTHONPATH=. python scripts/seed_user_mock_data.py
"""

import asyncio
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlmodel import select

from src.User.model import User
from src.User.utils import hash_password
from src.db.main import async_session

DEFAULT_PASSWORD = "123456"
TARGET_COUNT = 10

MOCK_USERS = [
    {
        "username": "zhangwei",
        "name": "张伟",
        "status": 1,
        "phone_number": "13800138001",
        "id_no": "110101199003151234",
        "position": "运维工程师",
        "address": "北京市朝阳区建国路88号",
        "department": "运维部",
    },
    {
        "username": "lina2024",
        "name": "李娜",
        "status": 1,
        "phone_number": "13900139002",
        "id_no": "310115198805221567",
        "position": "客服主管",
        "address": "上海市浦东新区世纪大道100号",
        "department": "客服部",
    },
    {
        "username": "wangqiang",
        "name": "王强",
        "status": 1,
        "phone_number": "13700137003",
        "id_no": "440106199112033890",
        "position": "后端开发",
        "address": "广州市天河区体育西路66号",
        "department": "技术部",
    },
    {
        "username": "zhaomin1",
        "name": "赵敏",
        "status": 0,
        "phone_number": "13600136004",
        "id_no": "330102199507184512",
        "position": "市场专员",
        "address": "杭州市西湖区文三路478号",
        "department": "市场部",
    },
    {
        "username": "liuyang1",
        "name": "刘洋",
        "status": 1,
        "phone_number": "13500135005",
        "id_no": "510104198702056789",
        "position": "财务分析师",
        "address": "成都市武侯区天府大道200号",
        "department": "财务部",
    },
    {
        "username": "chenfang",
        "name": "陈芳",
        "status": 1,
        "phone_number": "13400134006",
        "id_no": "420111199308127654",
        "position": "人事助理",
        "address": "武汉市洪山区珞喻路1037号",
        "department": "人事部",
    },
    {
        "username": "zhoujie1",
        "name": "周杰",
        "status": 1,
        "phone_number": "13300133007",
        "id_no": "320102199601098321",
        "position": "运营经理",
        "address": "南京市鼓楼区中山北路32号",
        "department": "运营部",
    },
    {
        "username": "wuting12",
        "name": "吴婷",
        "status": 1,
        "phone_number": "13200132008",
        "id_no": "500103199409156543",
        "position": "产品经理",
        "address": "重庆市渝中区解放碑步行街18号",
        "department": "产品部",
    },
    {
        "username": "zhengkai",
        "name": "郑凯",
        "status": 0,
        "phone_number": "13100131009",
        "id_no": "370102199811234567",
        "position": "测试工程师",
        "address": "济南市历下区经十路17923号",
        "department": "技术部",
    },
    {
        "username": "sunli888",
        "name": "孙丽",
        "status": 1,
        "phone_number": "13000130010",
        "id_no": "610104199205087890",
        "position": "行政专员",
        "address": "西安市雁塔区高新四路15号",
        "department": "人事部",
    },
]


async def seed():
    now = datetime(2026, 6, 15, 12, 0, 0)
    mock_usernames = {u["username"] for u in MOCK_USERS}

    async with async_session() as session:
        existing = list(
            (
                await session.exec(
                    select(User.username).where(User.username.in_(mock_usernames))
                )
            ).all()
        )
        existing_set = set(existing)

        if len(existing_set) >= TARGET_COUNT:
            print(
                f"users 表已有 {len(existing_set)} 条 mock 用户（目标 {TARGET_COUNT}），跳过插入"
            )
            return 0, [], list(existing_set)

        password_hash = hash_password(DEFAULT_PASSWORD)
        inserted_usernames: list[str] = []

        for data in MOCK_USERS:
            if data["username"] in existing_set:
                continue
            session.add(
                User(
                    username=data["username"],
                    name=data["name"],
                    status=data["status"],
                    password_hash=password_hash,
                    role="user",
                    phone_number=data["phone_number"],
                    id_no=data["id_no"],
                    position=data["position"],
                    address=data["address"],
                    department=data["department"],
                    created_at=now,
                    updated_at=now,
                )
            )
            inserted_usernames.append(data["username"])

        if inserted_usernames:
            await session.commit()

        skipped = len(existing_set)
        print(
            f"已插入 {len(inserted_usernames)} 条用户，跳过 {skipped} 条已存在用户"
        )
        return len(inserted_usernames), inserted_usernames, list(existing_set)


if __name__ == "__main__":
    inserted_count, added, skipped = asyncio.run(seed())
    if added:
        print("新增用户名:", ", ".join(added))
