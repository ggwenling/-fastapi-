from typing import Annotated

from fastapi import APIRouter, Depends
from starlette import status

from .schema import UserCreate, ApiResponse, UserLogin, UserListResponse, BaseUser, UserUpdate, UserBlur
from sqlmodel.ext.asyncio.session import AsyncSession
from src.db.main import get_session
from .exception import success
from .dependence import get_current_user
from .service import userService

service = userService()
router = APIRouter()


@router.post("", status_code=status.HTTP_201_CREATED, response_model=ApiResponse)
async def create_user(data: UserCreate, session: AsyncSession = Depends(get_session)):
    user = await service.create_user(data, session)
    return success(user, "创建成功", 201)


@router.post("/login", status_code=status.HTTP_200_OK, response_model=ApiResponse)
async def user_login(data: UserLogin, session: AsyncSession = Depends(get_session)):
    result = await service.user_login(data, session)
    return success(result, "登录成功", 200)


@router.get("/me", status_code=status.HTTP_200_OK, response_model=ApiResponse[BaseUser])
async def user_info(user: dict = Depends(get_current_user)):
    return success(user)


@router.get("", status_code=status.HTTP_200_OK, response_model=UserListResponse, dependencies=[Depends(get_current_user)])
async def list_users(
    data: Annotated[UserBlur, Depends()],
    session: AsyncSession = Depends(get_session),
):
    users = await service.get_all_users(data, session)
    return success(users)


@router.patch("/{id}", status_code=status.HTTP_200_OK, response_model=ApiResponse[BaseUser], dependencies=[Depends(get_current_user)])
async def update_user(id: int, data: UserUpdate, session: AsyncSession = Depends(get_session)):
    user = await service.update_user(id, data, session)
    return success(user)


@router.delete("/{id}", status_code=status.HTTP_200_OK, response_model=ApiResponse, dependencies=[Depends(get_current_user)])
async def delete_user(id: int, session: AsyncSession = Depends(get_session)):
    await service.delete_user(id, session)
    return success(None, "删除成功")
