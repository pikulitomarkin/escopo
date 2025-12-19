from fastapi import APIRouter, Depends, HTTPException
from app.schemas import UserCreate, Token, EntryContext, DecisionOut
from app.services import auth_service
from app.db.session import engine
from sqlmodel import Session, select
from app.models import User, ActionLog
from app.utils import security
from app.core.cognitive_core import decide_flow
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

bearer = HTTPBearer()
from typing import Dict

router = APIRouter()


@router.post("/users", status_code=201)
def create_user(payload: UserCreate):
    existing = None
    with Session(engine) as session:
        statement = select(User).where(User.username == payload.username)
        existing = session.exec(statement).first()
    if existing:
        raise HTTPException(status_code=400, detail="user exists")
    user = auth_service.create_user(payload.username, payload.password)
    return {"id": user.id, "username": user.username}


@router.post("/auth/login", response_model=Token)
def login(payload: UserCreate):
    user = auth_service.authenticate_user(payload.username, payload.password)
    if not user:
        raise HTTPException(status_code=401, detail="invalid credentials")
    token = auth_service.create_token_for_user(user)
    return {"access_token": token}


def get_current_user(creds: HTTPAuthorizationCredentials = Depends(bearer)):
    token = creds.credentials
    payload = security.decode_token(token)
    if not payload or "sub" not in payload:
        raise HTTPException(status_code=401, detail="Invalid token")
    user_id = int(payload["sub"])
    with Session(engine) as session:
        user = session.get(User, user_id)
        if not user:
            raise HTTPException(status_code=401, detail="User not found")
        return user


@router.post("/entry", response_model=DecisionOut)
def entry(context: EntryContext, current_user: User = Depends(get_current_user)):
    # Registrar ação de entrada
    with Session(engine) as session:
        log = ActionLog(user_id=current_user.id, action_type="entry", payload=str(context.context))
        session.add(log)
        session.commit()

    decision = decide_flow(current_user.id, context.context or {})

    return {"flow": decision.flow, "rationale": decision.rationale}


@router.get("/history/{user_id}")
def history(user_id: int):
    from app.models import Decision
    with Session(engine) as session:
        actions = session.exec(select(ActionLog).where(ActionLog.user_id == user_id)).all()
        decisions = session.exec(select(Decision).where(Decision.user_id == user_id)).all()
        return {"actions": actions, "decisions": decisions}
