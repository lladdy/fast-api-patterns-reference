from abc import ABC, abstractmethod

class Database(ABC):
    @abstractmethod
    def query(self, query_statement: str) -> dict:
        pass


class LiveDatabase(Database):
    """
    Mimics a live database connection for illustrative purposes.
    """
    def __init__(self, connection_url: str):
        self._connection_string = connection_url

    def query(self, query_statement: str) -> dict:
        return {"id": 1, "username": "live.database.username"}

class TestDatabase(Database):
    """
    Mimics a mock database connection for illustrative purposes.
    """
    def query(self, query_statement: str) -> dict:
        return {"id": 99, "username": "test.database.username"}


def build_live_database() -> Database:
    connection_url = "postgresql://user:password@localhost:5432/mydatabase"
    return LiveDatabase(connection_url)

def build_test_database() -> Database:
    return TestDatabase()