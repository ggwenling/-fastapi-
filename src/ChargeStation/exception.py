from src.exception import AppException
from fastapi import status
from typing import Any

def success(data: Any = None, message: str = "success", code: int = 200):
    return {
        "code":code,
        "message":message,
        "data":data
    }

def not_fount(message: str = "not found"):

    raise AppException(message, 404, status.HTTP_404_NOT_FOUND)


def station_exist() :
    raise AppException("充电站id已经存在",409,status_code=status.HTTP_409_CONFLICT)