from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordBearer

from app.auth.deps import get_current_user
from app.models import User

router = APIRouter(
    prefix="/users",
    tags=["Users"],
    dependencies=[Depends(get_current_user)]
)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


@router.get("/me")
def read_me(current_user: User = Depends(get_current_user)):

    return {
        "id": current_user.id,
        "email": current_user.email,
        "role": current_user.role
    }
