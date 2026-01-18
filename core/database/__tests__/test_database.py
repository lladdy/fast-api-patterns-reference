from core.database.database import (
    LiveDatabase,
    TestDatabase,
)

def test_live_database_query_returns_expected_payload():
    db = LiveDatabase("postgresql://user:password@localhost:5432/mydatabase")
    result = db.query("SELECT * FROM users WHERE id=1")
    assert result == {"id": 1, "username": "live.database.username"}


def test_test_database_query_returns_expected_payload():
    db = TestDatabase()
    result = db.query("SELECT * FROM users WHERE id=99")
    assert result == {"id": 99, "username": "test.database.username"}

