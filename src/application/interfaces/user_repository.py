from typing import Protocol

from src.domain.entities.user_entity import UserEntity


class UserRepository(Protocol):
    def get_list_user(self) -> list[UserEntity]: ...
