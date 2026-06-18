from fastapi import APIRouter, Depends, Query, status
from sqlmodel.ext.asyncio.session import AsyncSession

from src.db.main import get_session
from src.User.dependence import get_current_user

from .exception import success
from .schema import ApiResponse, StationCreate, StationBlur, StationRadio, StationUpdate
from .service import ChargeStationService

service = ChargeStationService()

router = APIRouter()


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    response_model=ApiResponse,
    dependencies=[Depends(get_current_user)],
)
async def create_station(data: StationCreate, session: AsyncSession = Depends(get_session)):
    new_station = await service.create_station(data, session)
    return success(new_station, "充电站创建成功", 201)


@router.get(
    "/radios",
    status_code=status.HTTP_200_OK,
    response_model=ApiResponse[list[StationRadio]],
    dependencies=[Depends(get_current_user)],
)
async def get_station_radios(session: AsyncSession = Depends(get_session)):
    station_radios = await service.get_station_radio(session)
    return success(station_radios, "获取充电站电台列表成功")


@router.get(
    "",
    status_code=status.HTTP_200_OK,
    response_model=ApiResponse,
    dependencies=[Depends(get_current_user)],
)
async def list_stations(
    name: str | None = Query(default=None),
    station_id: str | None = Query(default=None),
    status: int = Query(default=1),
    session: AsyncSession = Depends(get_session),
):
    data = StationBlur(name=name, station_id=station_id, status=status)
    station_list = await service.get_all_stations(data, session)
    return success(station_list, "获取充电站列表成功")


@router.patch("/{station_id}", status_code=status.HTTP_200_OK, response_model=ApiResponse, dependencies=[Depends(get_current_user)])
async def update_station(station_id: str, data: StationUpdate, session: AsyncSession = Depends(get_session)):
    result = await service.update_station(station_id, data, session)
    return success(result, "修改成功！")


@router.delete("/{station_id}", status_code=status.HTTP_200_OK, response_model=ApiResponse, dependencies=[Depends(get_current_user)])
async def delete_station(station_id: str, session: AsyncSession = Depends(get_session)):
    await service.delete_station(station_id, session)
    return success(message="删除成功")
