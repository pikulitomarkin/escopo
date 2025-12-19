from sqlmodel import SQLModel, create_engine, Session
from app.models import User, ActionLog, Decision
from app.core.config import DATABASE_URL

# Engine configurado a partir de config central
engine = create_engine(DATABASE_URL, echo=False, connect_args={"check_same_thread": False})


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session
