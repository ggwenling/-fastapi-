from fastapi import APIRouter, Depends, Query, status
from sqlmodel.ext.asyncio.session import AsyncSession

from src.db.main import get_session
from src.User.dependence import get_current_user

from .exception import success
from .schema import ApiResponse, PileBlur
from .service import ChargePileService

service = ChargePileService()

router = APIRouter()


@router.get("", status_code=status.HTTP_200_OK, response_model=ApiResponse, dependencies=[Depends(get_current_user)])
async def list_piles(
    station_id: str | None = Query(default=None),
    status: int = Query(default=0),
    session: AsyncSession = Depends(get_session),
):
    data = PileBlur(station_id=station_id, status=status)
    pile_list = await service.get_pile_list(data, session)
    return success(pile_list, "获取充电桩列表成功")
