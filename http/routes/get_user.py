from fastapi import APIRouter, Depends
from pydantic import BaseModel

from core.use_cases.get_user import GetUserUseCase
from http.dependencies.container import get_get_user_use_case

router = APIRouter()
class UserNotFoundError(Exception):
    pass

class UserResponse(BaseModel):
    id: int
    username: str

@router.get("/users/{user_id}", response_model=UserResponse)
def get_user(
    user_id: int,
    get_user_use_case: GetUserUseCase = Depends(get_get_user_use_case),
) -> UserResponse:
    user = get_user_use_case.execute(user_id)
    return UserResponse(id=user.id, username=user.username)