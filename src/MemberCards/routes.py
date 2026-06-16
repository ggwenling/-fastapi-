from fastapi import APIRouter,status,Depends

from src.ChargeOrder.exception import success
from src.User.dependence import get_current_user
from src.db.main import get_session
from sqlmodel.ext.asyncio.session import AsyncSession
from .service import MemberCardService

from .schema import ApiResponse,MemberBlur

service = MemberCardService()
router = APIRouter()

@router.post('/list',status_code=status.HTTP_200_OK,response_model=ApiResponse,dependencies=[Depends(get_current_user)])
async def get_member_card_list(data:MemberBlur,session:AsyncSession=Depends(get_session)):
    member_card_list = await service.get_member_list(data,session)
    return success(member_card_list,'获取会员卡列表成功')