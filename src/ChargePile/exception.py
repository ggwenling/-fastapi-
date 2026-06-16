from src.exception import AppException

from typing import Any

def success(data: Any = None, message: str = "success", code: int = 200):
    return {
        "code":code,
        "message":message,
        "data":data
    }


