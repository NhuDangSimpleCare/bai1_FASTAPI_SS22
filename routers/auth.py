from fastapi import APIRouter, status, Depends, HTTPException, security
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from sqlalchemy.orm import Session
from schemas.auth import UserRequest

from services.auth import register_user, login_user
from database import get_db

from security.jwt import decode_access_token
router = APIRouter(prefix="/api", tags=["Register"])

bearer_scheme = HTTPBearer()

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme)):
    token = credentials.credentials
    payload = decode_access_token(token)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token không hợp lệ hoặc đã hết hạn"
        )
    username = payload.get("sub")
    if not username:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token không hợp lệ"
        )
    return username

@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(user: UserRequest, db: Session = Depends(get_db)):
    return register_user(user=user, db=db)

@router.post("/login", status_code=status.HTTP_200_OK)
def login(req: UserRequest, db: Session= Depends(get_db)):
    return login_user(req=req, db=db)
@router.get("/profile", status_code=status.HTTP_200_OK)
def get_profile(username: str = Depends(get_current_user)):
    return {
        "message": f"Welcome, {username}!"
    }