from fastapi import FastAPI

from app.core.config import settings
from app.core.db import create_first_superuser
from app.api.routers import main_router



app = FastAPI(title=settings.app_title, description=settings.description)
app.include_router(main_router)


@app.on_event('startup')
async def startup():
    await create_first_superuser()


@app.get("/")
async def root():
    return {"message": "Приложение для благотворительного фонда кошек"}
