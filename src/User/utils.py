import logging
import uuid
from datetime import timedelta,datetime

from passlib.context import CryptContext
import jwt
from src.config import Config
#password哈希化
passwordHash= CryptContext(schemes=["argon2"], deprecated="auto")
ACCESS_TOKEN_EXPIRE_MINUTES = 60
def hash_password(password):

    password_hash = passwordHash.hash(password)
    return password_hash

#校验hash密码
def decode_hash(password:str,password_hash:str)->bool:
    return passwordHash.verify(password, password_hash)



#JWT创建函数
def create_access_token(user_data:dict,expires_delta:timedelta|None=None,refresh:bool=False):
    payload = {}
    payload['user'] = user_data
    payload['exp'] = datetime.now()+(expires_delta if expires_delta is not None else timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    payload['jti'] = str(uuid.uuid4())
    payload['refresh'] = refresh
    token = jwt.encode(
        payload,
        # 分配令牌的秘密密钥
        key=Config.JWT_SECRET_KEY,
        # 采用什么算法进行签名
        algorithm=Config.JWT_ALGORITHM
    )
    return token

def decode_token(token:str)->dict|None:
    try:
        token_data = jwt.decode(
            token,
            key=Config.JWT_SECRET_KEY,
            algorithms=[Config.JWT_ALGORITHM]
        )
        return token_data
    except jwt.ExpiredSignatureError as e :
        logging.error(e)
        return None
    except jwt.InvalidTokenError as e:
        logging.error(e)
        return None