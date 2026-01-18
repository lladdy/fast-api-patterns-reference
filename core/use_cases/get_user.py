from abc import ABC

from core.entities.user import User
from core.services.user import UserService


class GetUserUseCase(ABC):
    def execute(self, user_id: int) -> User:
        pass

class GetUserUseCaseImpl(GetUserUseCase):
    def __init__(self, user_service: UserService):
        self._user_service = user_service

    def execute(self, user_id: int) -> User:
        return self._user_service.get_user(user_id)