from fastapi import FastAPI

from src.presentation.api.v1.users import router as users_router
from src.infrastructure.config import settings

app = FastAPI(title=settings.app_name)
app.include_router(users_router)
