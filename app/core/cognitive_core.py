from typing import Dict, Any
from app.db.session import engine
from sqlmodel import Session, select
from app.models import Decision, User


def decide_flow(user_id: int, context: Dict[str, Any]) -> Decision:
    """Decisão simples baseada no progresso do usuário.

    Regras iniciais (intencionalmente simples):
    - se progress < 0.3 -> 'onboarding'
    - se 0.3 <= progress < 0.8 -> 'learning'
    - senão -> 'advanced'
    """
    with Session(engine) as session:
        user = session.get(User, user_id)
        progress = user.progress if user else 0.0

        if progress < 0.3:
            flow = "onboarding"
            rationale = "progress < 0.3"
        elif progress < 0.8:
            flow = "learning"
            rationale = "0.3 <= progress < 0.8"
        else:
            flow = "advanced"
            rationale = "progress >= 0.8"

        decision = Decision(user_id=user_id, flow=flow, rationale=rationale)
        session.add(decision)
        session.commit()
        session.refresh(decision)
        return decision
