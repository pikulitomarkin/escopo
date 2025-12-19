# Backend Fase 1 — Escopo Executivo

Este repositório contém a implementação mínima da Fase 1 descrita no escopo: backend modular com autenticação básica, núcleo cognitivo simples, registro e rastreabilidade.

Run (Windows):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Endpoints principais:
- `POST /users` — criar usuário (body: username, password)
- `POST /auth/login` — obter access token (body: username, password)
- `POST /entry` — endpoint de entrada que chama o núcleo cognitivo (Bearer token)
- `GET /history/{user_id}` — histórico de ações e decisões do usuário

Banco de dados: `./data/app.db` (SQLite)

Arquitetura de pastas:
- `app/api` — controllers/rotas
- `app/services` — regras de negócio e autenticação
- `app/core` — núcleo cognitivo
- `app/db` — sessão e inicialização do banco
- `app/models.py` — modelos de domínio/persistência (SQLModel)

Ambiente / variáveis importantes:
- `JWT_SECRET` — segredo para assinatura dos tokens JWT (mude para ambiente seguro em produção). O padrão é `change-me-in-prod` se não definido.
- `ACCESS_TOKEN_EXPIRE_MINUTES` — tempo de expiração do token (minutos). Padrão `1440` (24h).

Uso de `.env`:
- Copie `.env.example` para `.env` e ajuste `JWT_SECRET` antes de rodar em desenvolvimento.


