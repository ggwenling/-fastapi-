
from src.config import Config
from upstash_redis import Redis

from datetime import datetime, timezone
#创建redis实例
redis_client = Redis(
    url=Config.REDIS_HOST,
    token=Config.REDIS_TOKEN,
    #decode_responses:让 Redis 客户端把返回的 bytes 自动解码成 Python 的 str
)

async def destroy_token(token_data:dict):
    jti = token_data['jti']
    exp = token_data['exp']

    ttl = exp - datetime.now(timezone.utc).timestamp()
    redis_client.set(f"jwt:blacklist{jti}",jti,ex=ttl)

async def is_token_blacklisted(token_data:dict)->bool:
    jti = token_data['jti']
    #这个键存在返回1不存在返回0
    exist = redis_client.exists(f"jwt:blacklist{jti}")
    return exist ==1
