from sqlmodel import select, desc, func
from sqlmodel.ext.asyncio.session import AsyncSession
from.exception import user_exist_error,not_found,wrong_password
from .schema import UserCreate, BaseUser, UserLogin, UserUpdate, UserBlur
from .utils import hash_password,create_access_token,decode_hash
from .model import User

class userService:
    async def get_user_by_username(self,user_name:str,session:AsyncSession) -> User|None:
        statement = select(User).where(User.username == user_name).order_by(desc(User.id))
        user = await session.exec(statement)
        return user.first()
    async def create_user(self,data:UserCreate,session:AsyncSession) :

        old_user = await self.get_user_by_username(data.username,session)
        if old_user is  None:

            password_hash = hash_password(data.password)
            new_user = User(
                password_hash=password_hash,
                **data.model_dump(exclude={'password'})
            )
            session.add(new_user)
            await session.commit()
            await session.refresh(new_user)
            return new_user
        else:
           return user_exist_error()
    async def get_user_by_id(self,user_id:int,session:AsyncSession) -> BaseUser|None:
        statement = select(User).where(User.id == user_id).order_by(desc(User.id))
        user = await session.exec(statement)
        return user.first()

    async def get_all_users(self, data: UserBlur, session: AsyncSession) -> dict:
        statement = select(User).order_by(desc(User.id))
        if data.name:
            statement = statement.where(User.name.ilike(f"%{data.name}%"))
        if data.department:
            statement = statement.where(User.department == data.department)
        count_statement = select(func.count()).select_from(statement.subquery())
        total = int((await session.exec(count_statement)).one())
        offset = (data.page - 1) * data.pageSize
        page_statement = statement.offset(offset).limit(data.pageSize)
        user_list = await session.exec(page_statement)
        return {
            "list": list(user_list.all()),
            "total": total,
        }


    async def user_login(self,data:UserLogin,session:AsyncSession):
        user = await self.get_user_by_username(data.username,session)
        if user is None:
            return not_found('用户名输入错误')
        if decode_hash(data.password, user.password_hash):
            access_token= create_access_token(
                user_data={
                    "username":user.username,
                    "id":user.id,
                    "role":user.role
                }
            )
            refresh_token = create_access_token(
                user_data={
                    "username":user.username,
                    "id":user.id,
                    "role":user.role
                },refresh=True
            )
            return{
                "user":user,
                "access_token":access_token,
                "refresh_token":refresh_token,
            }
        else:
            return wrong_password()


    async def delete_user(self,user_name:str,session:AsyncSession):
        user = await self.get_user_by_username(user_name,session)
        if user is None:
            return not_found("该用户不存在")
        else:
            await session.delete(user)
            await session.commit()
            await session.refresh(user)
            return user

    async def update_user(self,user_id:int,data:UserUpdate,session:AsyncSession):
        update_data = data.model_dump()
        user = await self.get_user_by_id(user_id,session)
        if user is None:
            return not_found("该用户不存在")
        else:
            for key, value in update_data.items():
                setattr(user, key, value)
            await session.commit()
            await session.refresh(user)
            return user










