from fastapi import FastAPI
from sqlmodel import SQLModel
from contextlib import asynccontextmanager

from src.User.model import User
from src.ChargeStation.model import ChargeStation
from src.ChargePile.model import ChargePile
from src.ChargeRevenue.model import ChargeRevenue
from src.ChargeOrder.model import ChargeOrder
from src.MemberCards.model import MemberCards
from src.MemberTransactions.model import MemberTransactions
from .exception_handlers import register_exception_handlers
from .middleware import add_middleware

#engine
from src.db.main import engine

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)

    yield


#engine.begin() = 打开数据库连接事务
#SQLModel.metadata.create_all = 根据 SQLModel 模型创建表
#conn.run_sync(...) = 在异步连接里运行同步的建表函数
app = FastAPI(lifespan=lifespan)
register_exception_handlers(app)
add_middleware(app)


#user
from src.User.routes import router
app.include_router(router,prefix="/users")

#charge_station
from src.ChargeStation.routes import router
app.include_router(router,prefix="/charge/stations")

#charge_pile
from src.ChargePile.routes import router
app.include_router(router,prefix="/charge/piles")


#charge_revenue
from src.ChargeRevenue.routes import router
app.include_router(router,prefix="/charge/revenue")

#charge_order
from src.ChargeOrder.routes import router
app.include_router(router,prefix="/charge/orders")

#member_cards
from src.MemberCards.routes import router
app.include_router(router,prefix="/member/cards")

#member_transactions
from src.MemberTransactions.routes import router
app.include_router(router,prefix="/member/transactions")