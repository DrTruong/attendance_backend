from fastapi import APIRouter, Depends

from src.application.use_cases.users.get_list_user import GetListUserUseCase
from src.domain.entities.user_entity import UserEntity
from src.presentation.dependencies import get_list_user_usecase

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/")
def get_list_user(usecase: GetListUserUseCase = Depends(get_list_user_usecase)) -> dict[str, list[UserEntity]]:
    try:
        return {"users": usecase.execute()}
    except Exception as e:
        raise Exception(e)
