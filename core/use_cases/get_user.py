from abc import ABC

from core.entities.user import User
from core.services.user import UserService


class UserNotFoundError(Exception):
    """Raised when a user cannot be found by the provided identifier."""
    pass


class GetUserUseCase(ABC):
    def execute(self, user_id: int) -> User:
        """Fetch a user by id or raise UserNotFoundError if absent."""
        pass

class GetUserUseCaseImpl(GetUserUseCase):
    def __init__(self, user_service: UserService):
        self._user_service = user_service

    def execute(self, user_id: int) -> User:
        user = self._user_service.get_user(user_id)
        if not user:
            raise UserNotFoundError(f"User with id={user_id} not found")
        return user