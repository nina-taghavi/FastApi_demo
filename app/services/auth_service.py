from fastapi import HTTPException
from app.utils.file_manager import load_users, save_users
from app.models.user import UserInDB
from app.core.security import hash_password, verify_password, create_access_token
from datetime import timedelta

def get_user(username: str):
    users = load_users()
    for user in users:
        if user["username"] == username:
            return UserInDB(**user)
    return None

def register_user(username: str, password: str):
    users = load_users()
    if any(u["username"] == username for u in users):
        raise HTTPException(status_code=400, detail="User already exists")

    # Generate new ID
    new_id = max([u["id"] for u in users], default=0) + 1

    new_user = {
        "id": new_id,
        "username": username,
        "hashed_password": hash_password(password)
    }

    users.append(new_user)
    save_users(users)
    return {"msg": "User registered successfully", "id": new_id}

def authenticate_user(username: str, password: str):
    user = get_user(username)
    if not user or not verify_password(password, user.hashed_password):
        return None
    return user

def login_user(username: str, password: str):
    user = authenticate_user(username, password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token_expires = timedelta(minutes=30)
    token = create_access_token({"sub": user.username}, token_expires)
    return {"access_token": token, "token_type": "bearer"}
