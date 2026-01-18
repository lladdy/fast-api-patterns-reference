from abc import abstractmethod, ABC
from typing import Container

from fastapi import Depends
from starlette.requests import Request

from core.database.database import Database, build_live_database
from core.repositories.user import UserRepository, UserRepositoryImpl
from core.services.user import UserService, UserServiceImpl
from core.use_cases.get_user import GetUserUseCaseImpl, GetUserUseCase


class AppDependenciesContainer(ABC):
    @abstractmethod
    @property
    def db(self) -> Database:
        pass


class ConcreteAppDependenciesContainer(AppDependenciesContainer):
    def __init__(self, db: Database):
        self._db = db

    @property
    def db(self) -> Database:
        return self._db


def build_app_dependencies_container() -> AppDependenciesContainer:
    db = build_live_database()
    return ConcreteAppDependenciesContainer(db=db)


def get_container(request: Request) -> Container:
    return request.app.state.container


def get_db(request: Request) -> Database:
    return request.app.state.container.db


def get_user_repository(
    db: Database = Depends(get_db),
) -> UserRepository:
    return UserRepositoryImpl(db)


def get_user_service(
    user_repository: UserRepository = Depends(get_user_repository),
) -> UserService:
    return UserServiceImpl(user_repository=user_repository)


def get_get_user_use_case(
    user_service: UserService = Depends(get_user_service),
) -> GetUserUseCase:
    return GetUserUseCaseImpl(user_service)
