from sqlalchemy import select
from sqlalchemy.orm import Session

from src.application.interfaces.user_repository import UserRepository
from src.infrastructure.persistence.models.generated_models import Users
from src.domain.entities.user_entity import UserEntity


class UserRepositoryImpl(UserRepository):
    def __init__(self, db: Session) -> None:
        self.db = db

    @staticmethod
    def _to_entity(model: Users) -> UserEntity:
        return UserEntity(
            id=model.id,
            username=model.username,
            fullname=model.fullname,
            age=model.age,
            avatar_url=model.avatarurl,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    def get_list_user(self) -> list[UserEntity]:
        statement = select(Users)
        result = self.db.execute(statement)
        user_entities = [self._to_entity(user) for user in result.scalars().all()]
        return user_entities
