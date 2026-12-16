from src.application.interfaces.user_repository import UserRepository
from src.domain.entities.user_entity import UserEntity


class GetListUserUseCase:
    def __init__(self, users: UserRepository) -> None:
        self.users = users

    def execute(self) -> list[UserEntity]:
        try:
            return self.users.get_list_user()
        except Exception as e:
            raise Exception(e)
