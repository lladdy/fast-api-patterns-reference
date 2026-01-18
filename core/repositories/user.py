from abc import ABC, abstractmethod

from database.database import Database
from entities.user import User


class UserRepository(ABC):
    @abstractmethod
    def fetch_user(self, user_id: int) -> User:
        pass

class UserRepositoryImpl(UserRepository):
    def __init__(self, db: Database):
        self._db = db

    def fetch_user(self, user_id: int) -> User:
        query_statement = (f"this query statement doesn't matter, "
                           f"it's just for illustration. user_id={user_id}")
        user = self._db.query(query_statement)
        return User(id=user["id"], username=user["username"])

