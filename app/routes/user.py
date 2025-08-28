from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordBearer
from app.core.security import decode_token
from app.services.auth_service import get_user

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")
router = APIRouter(prefix="/users", tags=["users"])

@router.get("/me")
def read_me(token: str = Depends(oauth2_scheme)):
    username = decode_token(token)
    user = get_user(username)
    return {"id": user.id, "username": user.username}
