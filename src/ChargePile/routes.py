from fastapi import APIRouter, Depends,status
from .schema import ApiResponse,PileBlur
router = APIRouter()
from src.db.main import get_session
from sqlmodel.ext.asyncio.session import AsyncSession
from .exception import success

from src.User.dependence import get_current_user

from .service import ChargePileService
service = ChargePileService()


@router.post("/all",status_code=status.HTTP_200_OK,response_model=ApiResponse,dependencies=[Depends(get_current_user)])
async def get_all_piles(data:PileBlur,session:AsyncSession=Depends(get_session)):
    pile_list = await service.get_pile_list(data,session)
    return success(pile_list,"获取充电桩列表成功")
