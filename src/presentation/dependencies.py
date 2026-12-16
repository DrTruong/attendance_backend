from fastapi import Depends
from sqlalchemy.orm import Session

from src.application.use_cases.users.get_list_user import GetListUserUseCase
from src.infrastructure.persistence.database import get_db
from src.infrastructure.persistence.repositories.user_repository_impl import UserRepositoryImpl


def get_list_user_usecase(db: Session = Depends(get_db)) -> GetListUserUseCase:
    repository = UserRepositoryImpl(db)
    usecase = GetListUserUseCase(repository)
    return usecase
