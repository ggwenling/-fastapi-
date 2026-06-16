from fastapi import APIRouter
from .service import ChargeOrderService
from .schema import ApiResponse, OrderList, OrderBlur, OrderDetail
from src.db.main import get_session
from sqlmodel.ext.asyncio.session import AsyncSession
from src.User.dependence import get_current_user
from fastapi import Depends, status
from .exception import success

service = ChargeOrderService()
router = APIRouter()

@router.post('/list',status_code=status.HTTP_200_OK,response_model=ApiResponse[list[OrderList]],dependencies=[Depends(get_current_user)])
async def get_order_list(data: OrderBlur, session: AsyncSession = Depends(get_session)):
    order_list = await service.get_order_list(data, session)
    return success(order_list, '获取充电订单列表成功')

@router.get('/{order_id}',status_code=status.HTTP_200_OK,response_model=ApiResponse[OrderDetail],dependencies=[Depends(get_current_user)])
async def get_order_detail(order_id: str, session: AsyncSession = Depends(get_session)):
    order_detail = await service.get_order_detail(order_id, session)
    return success(order_detail, '获取充电订单详情成功')
