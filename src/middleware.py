from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.requests import Request
from fastapi.middleware.cors import CORSMiddleware
from starlette import status

from .exception import AppException

def add_middleware(app:FastAPI):
    #解决跨域问题
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:5173"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],

    )
    @app.middleware("http")
    async def auth_middleware(request:Request,call_next):
        if request.url.path == "/users/login":
            return await call_next(request)
        if request.url.path == "/users" and request.method == "POST":
            return await call_next(request)
        token = request.headers.get("Authorization")
        # 放行浏览器的跨域预检请求
        if request.method == "OPTIONS":
            return await call_next(request)


        if token is None:
           return JSONResponse(
               status_code=status.HTTP_401_UNAUTHORIZED,
               content={
                   "message":'请在请求头携带token！',
                   "code":401,
                   "data":None
               }
           )
        else:
            return await call_next(request)

