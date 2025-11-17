# from typing import Optional, Dict, Any
# from sqlalchemy import select
# from sqlalchemy.ext.asyncio import AsyncSession

# from app.models.user import User
# from app.schemas.user import UserCreate, UserUpdate
# from app.core.user import get_password_hash


# class CRUDUser:
    
#     async def get(self, session: AsyncSession, id: int) -> Optional[User]:
#         db_obj = await session.execute(
#             select(User).where(User.id == id)
#         )
#         return db_obj.scalars().first()
    
#     async def get_by_email(self, session: AsyncSession, email: str) -> Optional[User]:
#         db_obj = await session.execute(
#             select(User).where(User.email == email)
#         )
#         return db_obj.scalars().first()
    
#     async def create(self, session: AsyncSession, obj_in: UserCreate) -> Dict[str, Any]:
#         """Создать пользователя и вернуть данные для схемы."""
#         user_dict = obj_in.dict()
        
#         db_obj = User(
#             email=user_dict['email'],
#             hashed_password=get_password_hash(user_dict['password']),
#             is_active=user_dict.get('is_active', True),
#             is_superuser=user_dict.get('is_superuser', False),
#             is_verified=user_dict.get('is_verified', False)
#         )
#         session.add(db_obj)
#         await session.commit()
#         await session.refresh(db_obj)
        
#         # Возвращаем данные в формате, понятном для Pydantic
#         return {
#             'id': db_obj.id,
#             'email': db_obj.email,
#             'is_active': db_obj.is_active,
#             'is_superuser': db_obj.is_superuser,
#             'is_verified': db_obj.is_verified
#         }
    
#     async def update(
#         self, 
#         session: AsyncSession, 
#         db_obj: User, 
#         obj_in: UserUpdate
#     ) -> Dict[str, Any]:
#         """Обновить пользователя и вернуть данные для схемы."""
#         update_data = obj_in.dict(exclude_unset=True)
        
#         if 'password' in update_data:
#             update_data['hashed_password'] = get_password_hash(update_data.pop('password'))
        
#         for field, value in update_data.items():
#             if hasattr(db_obj, field):
#                 setattr(db_obj, field, value)
        
#         session.add(db_obj)
#         await session.commit()
#         await session.refresh(db_obj)
        
#         return {
#             'id': db_obj.id,
#             'email': db_obj.email,
#             'is_active': db_obj.is_active,
#             'is_superuser': db_obj.is_superuser,
#             'is_verified': db_obj.is_verified
#         }

# user_crud = CRUDUser()
from typing import Optional, Dict, Any
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import ValidationError

from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from app.core.user import get_password_hash


class CRUDUser:
    
    async def get(self, session: AsyncSession, id: int) -> Optional[User]:
        db_obj = await session.execute(
            select(User).where(User.id == id)
        )
        return db_obj.scalars().first()
    
    async def get_by_email(self, session: AsyncSession, email: str) -> Optional[User]:
        db_obj = await session.execute(
            select(User).where(User.email == email)
        )
        return db_obj.scalars().first()
    
    async def create(self, session: AsyncSession, obj_in: UserCreate) -> Dict[str, Any]:
        """Создать пользователя и вернуть данные для схемы."""
        try:
            user_dict = obj_in.dict()
            
            db_obj = User(
                email=user_dict['email'],
                hashed_password=get_password_hash(user_dict['password']),
                is_active=user_dict.get('is_active', True),
                is_superuser=user_dict.get('is_superuser', False),
                is_verified=user_dict.get('is_verified', False)
            )
            session.add(db_obj)
            await session.commit()
            await session.refresh(db_obj)

            return {
                'id': db_obj.id,
                'email': db_obj.email,
                'is_active': db_obj.is_active,
                'is_superuser': db_obj.is_superuser,
                'is_verified': db_obj.is_verified
            }
        except Exception as e:
            await session.rollback()
            raise ValueError(f"Ошибка при создании пользователя: {str(e)}")

user_crud = CRUDUser()