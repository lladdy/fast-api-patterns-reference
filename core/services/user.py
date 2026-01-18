from abc import ABC, abstractmethod

from core.entities.user import User
from core.repositories.user import UserRepository


class UserService(ABC):
    @abstractmethod
    def get_user(self, user_id: int) -> User:
        pass

class UserServiceImpl(UserService):
    def __init__(self, user_repository: UserRepository):
        self._user_repository = user_repository

    def get_user(self, user_id: int) -> User:
        return self._user_repository.fetch_user(user_id)

