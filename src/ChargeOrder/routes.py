from fastapi import APIRouter, Depends, Query, status
from sqlmodel.ext.asyncio.session import AsyncSession

from src.db.main import get_session
from src.User.dependence import get_current_user

from .exception import success
from .schema import ApiResponse, OrderList, OrderBlur, OrderDetail
from .service import ChargeOrderService

service = ChargeOrderService()
router = APIRouter()


@router.get("", status_code=status.HTTP_200_OK, response_model=ApiResponse[list[OrderList]], dependencies=[Depends(get_current_user)])
async def list_orders(
    order_id: str | None = Query(default=None),
    status: int = Query(default=0),
    pile_code: str | None = Query(default=None),
    name: str | None = Query(default=None),
    start_time: str | None = Query(default=None),
    end_time: str | None = Query(default=None),
    session: AsyncSession = Depends(get_session),
):
    data = OrderBlur(
        order_id=order_id,
        status=status,
        pile_code=pile_code,
        name=name,
        start_time=start_time,
        end_time=end_time,
    )
    order_list = await service.get_order_list(data, session)
    return success(order_list, "获取充电订单列表成功")


@router.get("/{order_id}", status_code=status.HTTP_200_OK, response_model=ApiResponse[OrderDetail], dependencies=[Depends(get_current_user)])
async def get_order_detail(order_id: str, session: AsyncSession = Depends(get_session)):
    order_detail = await service.get_order_detail(order_id, session)
    return success(order_detail, "获取充电订单详情成功")
