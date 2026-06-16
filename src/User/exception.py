from typing import Any

from src.exception import AppException
from fastapi import status

def success(data: Any = None, message: str = "success", code: int = 200):
    return {
        "code":code,
        "message":message,
        "data":data
    }

def not_found(message:str='未找到该资源'):
    raise AppException(message,404,status.HTTP_404_NOT_FOUND)









#具体类
def user_exist_error():
    raise AppException("账号已存在",409,status.HTTP_409_CONFLICT)


def wrong_password():
    raise AppException('密码输入错误',401,status.HTTP_401_UNAUTHORIZED)