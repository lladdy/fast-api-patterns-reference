from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from core.use_cases.get_user import GetUserUseCase, UserNotFoundError
from http.dependencies.container import get_get_user_use_case

router = APIRouter()

class GetUserResponse(BaseModel):
    id: int
    username: str

@router.get("/users/{user_id}", response_model=GetUserResponse)
def get_user(
    user_id: int,
    get_user_use_case: GetUserUseCase = Depends(get_get_user_use_case),
) -> GetUserResponse:
    try:
        user = get_user_use_case.execute(user_id)
    except UserNotFoundError as e:
        # Map domain-level not-found to HTTP 404 for proper client semantics
        raise HTTPException(status_code=404, detail=str(e))
    return GetUserResponse(id=user.id, username=user.username)