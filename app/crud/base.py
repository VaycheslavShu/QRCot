# from typing import Any, Dict, Generic, List, Optional, Type, TypeVar, Union

# from fastapi.encoders import jsonable_encoder
# from pydantic import BaseModel
# from sqlalchemy import select
# from sqlalchemy.ext.asyncio import AsyncSession

# from app.core.db import Base

# ModelType = TypeVar("ModelType", bound=Base)
# CreateSchemaType = TypeVar("CreateSchemaType", bound=BaseModel)
# UpdateSchemaType = TypeVar("UpdateSchemaType", bound=BaseModel)


# class CRUDBase(Generic[ModelType, CreateSchemaType, UpdateSchemaType]):
    
#     def __init__(self, model: Type[ModelType] = None):
#         """
#         CRUD объект с default операциями Create, Read, Update, Delete.
#         """
#         if model is None:
#             # Получаем модель из generic параметров
#             model = self.__orig_bases__[0].__args__[0]
#         self.model = model

#     async def get(self, session: AsyncSession, id: Any) -> Optional[ModelType]:
#         db_obj = await session.execute(
#             select(self.model).where(self.model.id == id)
#         )
#         return db_obj.scalars().first()

#     async def get_multi(self, session: AsyncSession) -> List[ModelType]:
#         db_objs = await session.execute(select(self.model))
#         return db_objs.scalars().all()

#     async def create(
#         self, session: AsyncSession, obj_in: CreateSchemaType
#     ) -> ModelType:
#         obj_in_data = obj_in.dict()
#         db_obj = self.model(**obj_in_data)
#         session.add(db_obj)
#         await session.commit()
#         await session.refresh(db_obj)
#         return db_obj

#     async def update(
#         self,
#         session: AsyncSession,
#         db_obj: ModelType,
#         obj_in: Union[UpdateSchemaType, Dict[str, Any]]
#     ) -> ModelType:
#         obj_data = jsonable_encoder(db_obj)
#         if isinstance(obj_in, dict):
#             update_data = obj_in
#         else:
#             update_data = obj_in.dict(exclude_unset=True)
#         for field in obj_data:
#             if field in update_data:
#                 setattr(db_obj, field, update_data[field])
#         session.add(db_obj)
#         await session.commit()
#         await session.refresh(db_obj)
#         return db_obj

#     async def remove(self, session: AsyncSession, id: int) -> ModelType:
#         db_obj = await session.execute(
#             select(self.model).where(self.model.id == id)
#         )
#         db_obj = db_obj.scalars().first()
#         await session.delete(db_obj)
#         await session.commit()
#         return db_obj
from typing import Any, Dict, Generic, List, Optional, Type, TypeVar, Union

from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.db import Base

ModelType = TypeVar("ModelType", bound=Base)
CreateSchemaType = TypeVar("CreateSchemaType", bound=BaseModel)
UpdateSchemaType = TypeVar("UpdateSchemaType", bound=BaseModel)


class CRUDBase(Generic[ModelType, CreateSchemaType, UpdateSchemaType]):
    
    def __init__(self, model: Type[ModelType]):
        self.model = model

    async def get(self, session: AsyncSession, id: Any) -> Optional[ModelType]:
        """Получить объект по ID."""
        db_obj = await session.execute(
            select(self.model).where(self.model.id == id)
        )
        return db_obj.scalars().first()

    async def get_multi(
        self, session: AsyncSession, skip: int = 0, limit: int = 100
    ) -> List[ModelType]:
        """Получить несколько объектов."""
        db_objs = await session.execute(
            select(self.model).offset(skip).limit(limit)
        )
        return db_objs.scalars().all()

    async def create(
        self, session: AsyncSession, obj_in: CreateSchemaType
    ) -> ModelType:
        """Создать новый объект."""
        obj_in_data = obj_in.dict()
        db_obj = self.model(**obj_in_data)
        session.add(db_obj)
        await session.commit()
        await session.refresh(db_obj)
        return db_obj

    async def update(
        self,
        session: AsyncSession,
        db_obj: ModelType,
        obj_in: Union[UpdateSchemaType, Dict[str, Any]]
    ) -> ModelType:
        """Обновить объект."""
        obj_data = jsonable_encoder(db_obj)
        if isinstance(obj_in, dict):
            update_data = obj_in
        else:
            update_data = obj_in.dict(exclude_unset=True)
        for field in obj_data:
            if field in update_data:
                setattr(db_obj, field, update_data[field])
        session.add(db_obj)
        await session.commit()
        await session.refresh(db_obj)
        return db_obj

    async def remove(self, session: AsyncSession, id: int) -> ModelType:
        """Удалить объект."""
        db_obj = await session.execute(
            select(self.model).where(self.model.id == id)
        )
        db_obj = db_obj.scalars().first()
        await session.delete(db_obj)
        await session.commit()
        return db_obj