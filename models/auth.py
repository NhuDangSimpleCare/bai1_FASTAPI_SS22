from database import Base
from sqlalchemy import Column, String, Integer
class UserModel(Base):
    __tablename__= "users"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
        index=True
    )

    username = Column(
        String(100),
        unique=True,
        nullable=False
    )

    hashed_password = Column(
        String(225),
        nullable=False
    )
