from fastapi.security import HTTPBearer
from fastapi import Request,Depends,HTTPException,status
from sqlmodel.ext.asyncio.session import AsyncSession
from .utils import decode_token
from src.db.main import get_session
from .model import User
from .exception import not_found
from .service import userService
from src.db.redis import is_token_blacklisted
service = userService()
from .schema import BaseUser

class TokenBearer(HTTPBearer):
    def __init__(self, auto_error: bool = True):
        super().__init__(auto_error=auto_error)
    async def __call__(self, request: Request) -> dict | None:
       creds = await super().__call__(request)

       if creds is None:
           return None
       token = creds.credentials
       token_data = decode_token(token)
       if token_data is None:
           raise HTTPException(
               status_code=status.HTTP_403_FORBIDDEN,
               detail="Invalid token or expired",
           )
       if await is_token_blacklisted(token_data):
           raise HTTPException(
               status_code=status.HTTP_403_FORBIDDEN,
               detail="token is blacklisted",
           )

       self.verify_token(token_data)
       return token_data
    def verify_token(self, token_data: dict) -> None:
        raise NotImplementedError("子类必须实现 verify_token 方法")


class AccessTokenBearer(TokenBearer):
    def verify_token(self, token_data: dict) -> None:
        if token_data and token_data["refresh"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access token is invalid",
            )
class RefreshTokenBearer(TokenBearer):
    def verify_token(self, token_data: dict) -> None:
        if token_data and not token_data["refresh"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Refresh token is invalid",
            )


async def get_current_user(token_data: dict = Depends(AccessTokenBearer()),session:AsyncSession=Depends(get_session))->User:
    user_name = token_data['user']['username']
    user = await service.get_user_by_username(user_name,session)
    if user is None:
        return not_found('User not found')
    return user
