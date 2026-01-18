from fastapi import FastAPI

from http.dependencies.container import  AppDependenciesContainer
from http.routes.get_user import router as get_user_router

def create_app(container: AppDependenciesContainer) -> FastAPI:
    app = FastAPI()
    app.state.container = container

    app.include_router(get_user_router)

    return app