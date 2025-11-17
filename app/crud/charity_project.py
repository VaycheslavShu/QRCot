# # from app.crud.base import CRUDBase
# # from app.models.charity_project import CharityProject


# # class CRUDCharityProject(CRUDBase):
# #     pass


# # charity_project_crud = CRUDCharityProject(CharityProject)
# from typing import List, Optional
# from sqlalchemy import select
# from sqlalchemy.ext.asyncio import AsyncSession

# from app.crud.base import CRUDBase
# from app.models.charity_project import CharityProject
# from app.schemas.charity_project import (
#     CharityProjectCreate, CharityProjectUpdate
# )


# class CRUDCharityProject(
#     CRUDBase[CharityProject, CharityProjectCreate, CharityProjectUpdate]
# ):
    
#     def __init__(self):
#         super().__init__(CharityProject)
    

#     async def get_project_by_name(
#         self, session: AsyncSession, name: str
#     ) -> Optional[CharityProject]:
#         """Получить проект по имени."""
#         db_obj = await session.execute(
#             select(CharityProject).where(CharityProject.name == name)
#         )
#         return db_obj.scalars().first()
#     async def get_multi_not_fully_invested(
#         self, session: AsyncSession
#     ) -> List[CharityProject]:
#         """Получить не полностью инвестированные проекты."""
#         projects = await session.execute(
#             select(CharityProject).where(
#                 CharityProject.fully_invested == False  # noqa
#             ).order_by(CharityProject.create_date)
#         )
#         return projects.scalars().all()


# charity_project_crud = CRUDCharityProject()
from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.base import CRUDBase
from app.models.charity_project import CharityProject
from app.schemas.charity_project import (
    CharityProjectCreate, CharityProjectUpdate
)


class CRUDCharityProject(
    CRUDBase[CharityProject, CharityProjectCreate, CharityProjectUpdate]
):
    
    def __init__(self):
        super().__init__(CharityProject)
    
    async def get_project_by_name(
        self, session: AsyncSession, name: str
    ) -> Optional[CharityProject]:
        """Получить проект по имени."""
        db_obj = await session.execute(
            select(CharityProject).where(CharityProject.name == name)
        )
        return db_obj.scalars().first()
    
    async def get_multi_not_fully_invested(
        self, session: AsyncSession
    ) -> List[CharityProject]:
        """Получить не полностью инвестированные проекты."""
        projects = await session.execute(
            select(CharityProject).where(
                CharityProject.fully_invested == False  # noqa
            ).order_by(CharityProject.create_date)
        )
        return projects.scalars().all()


charity_project_crud = CRUDCharityProject()