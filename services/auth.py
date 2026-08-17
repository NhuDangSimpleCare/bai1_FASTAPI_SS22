from sqlalchemy.orm import Session
from schemas.auth import UserRequest
from models.auth import UserModel
from fastapi import HTTPException, status
from security.password import hash_password, veryfi_password
from security.jwt import create_access_token
def register_user(user: UserRequest, db: Session):
    check_username = db.query(UserModel).filter(UserModel.username == user.username).first()
    if check_username:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Tên tài khoản đã tồn tại"
        )
    password = hash_password(user.password)
    new_user = UserModel(
        username = user.username,
        hashed_password = password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

def login_user(req: UserRequest, db: Session):
    check_user = db.query(UserModel).filter(UserModel.username == req.username).first()
    if not check_user or not veryfi_password(req.password, check_user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Invalid username or password"
        )
    access_token = create_access_token(check_user.id)

    return {
        "access_token": access_token,
        "token_type": "bearer" 
    }