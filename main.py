from http.app import create_app
from http.dependencies.container import build_app_dependencies_container

container = build_app_dependencies_container()
app = create_app(container)