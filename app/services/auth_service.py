from typing import Optional
from app.models import User
from app.db.session import engine
from sqlmodel import Session, select
from app.utils.security import verify_password, hash_password, create_access_token


def authenticate_user(username: str, password: str) -> Optional[User]:
    with Session(engine) as session:
        statement = select(User).where(User.username == username)
        user = session.exec(statement).first()
        if not user:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        return user


def create_user(username: str, password: str) -> User:
    with Session(engine) as session:
        user = User(username=username, hashed_password=hash_password(password))
        session.add(user)
        session.commit()
        session.refresh(user)
        return user


def create_token_for_user(user: User) -> str:
    return create_access_token(str(user.id))
