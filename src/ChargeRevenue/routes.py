from fastapi import APIRouter
from .service import ChargeRevenueService
from .schema import ApiResponse,RenvenueList,RevenueBlur
from src.db.main import get_session
from sqlmodel.ext.asyncio.session import AsyncSession
from src.User.dependence import get_current_user
from fastapi import Depends,status
from .exception import success

service = ChargeRevenueService()    
router = APIRouter()

@router.post('/list',status_code=status.HTTP_200_OK,response_model=ApiResponse[list[RenvenueList]],dependencies=[Depends(get_current_user)])
async def get_charge_revenue_list(data: RevenueBlur,session:AsyncSession=Depends(get_session)):
    revenue_list = await service.get_charge_revenue_list(data.name,session)
    return success(revenue_list,'获取充电站营收列表成功')