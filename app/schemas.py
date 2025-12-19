from pydantic import BaseModel
from typing import Optional, Any


class UserCreate(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class EntryContext(BaseModel):
    context: Optional[dict] = None


class DecisionOut(BaseModel):
    flow: str
    rationale: Optional[str] = None
