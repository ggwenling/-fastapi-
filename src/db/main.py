from sqlalchemy.ext.asyncio import create_async_engine,async_sessionmaker
from sqlmodel.ext.asyncio.session import AsyncSession
from src.config import Config

engine =create_async_engine(
    url=Config.DATABASE_URL,
    echo=False
)

async_session = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
    class_=AsyncSession)

async def get_session():
    async with async_session() as session:
        yield session

