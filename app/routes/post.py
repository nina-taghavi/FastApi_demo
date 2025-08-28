from fastapi import APIRouter, Depends
from app.core.deps import get_current_user
from app.models.user import UserInDB

router = APIRouter(prefix="/posts", tags=["posts"])

@router.get("/")
def get_posts(current_user: UserInDB = Depends(get_current_user)):
    return {
        "msg": f"Hello {current_user.username}, here are your posts",
        "user_id": current_user.id
    }

@router.post("/")
def create_post(content: str, current_user: UserInDB = Depends(get_current_user)):
    return {
        "msg": f"Post created by {current_user.username}",
        "content": content
    }
