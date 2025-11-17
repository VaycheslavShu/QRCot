from fastapi import APIRouter

from app.api.endpoints import (
    charity_project_router, donation_router, users_router, auth_router
)

main_router = APIRouter()
main_router.include_router(
    charity_project_router,
    prefix='/charity_project',
    tags=['Charity Projects']
)
main_router.include_router(
    donation_router, prefix='/donation', tags=['Donations']
)
main_router.include_router(
    auth_router,
    prefix='/auth',
    tags=['Auth']
)
main_router.include_router(users_router)