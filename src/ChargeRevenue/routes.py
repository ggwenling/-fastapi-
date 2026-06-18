from fastapi import APIRouter, Depends, Query, status
from sqlmodel.ext.asyncio.session import AsyncSession

from src.db.main import get_session
from src.User.dependence import get_current_user

from .exception import success
from .schema import ApiResponse, RenvenueList
from .service import ChargeRevenueService

service = ChargeRevenueService()
router = APIRouter()


@router.get("", status_code=status.HTTP_200_OK, response_model=ApiResponse[list[RenvenueList]], dependencies=[Depends(get_current_user)])
async def list_revenue(
    name: str | None = Query(default=None),
    session: AsyncSession = Depends(get_session),
):
    revenue_list = await service.get_charge_revenue_list(name, session)
    return success(revenue_list, "获取充电站营收列表成功")
