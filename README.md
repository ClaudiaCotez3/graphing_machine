# FastAPI Backend Base (Flat Structure) — PostgreSQL + SQLAlchemy + Alembic

Estructura **plana** solicitada: **controllers/**, **services/**, **models/**, **schemas/**, más **db/**, **core/** y **main.py**. Sin carpeta `api/`.

## Requisitos
- Python 3.10+
- PostgreSQL 13+

## Instalación
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
alembic upgrade head
uvicorn main:app --reload
```

## Variables de entorno
- `DATABASE_URL` (obligatoria) — p.ej. `postgresql+psycopg://postgres:postgres@localhost:5432/fastapi_flat`
- `PROJECT_NAME` (opcional)

## Endpoints
- `GET /health`
- CRUD `User` en `/users`

## Estructura
```
controllers/
  users.py
services/
  user_service.py
models/
  user.py
schemas/
  user.py
db/
  base.py
  session.py
core/
  config.py
main.py
alembic/
  env.py
  versions/<timestamp>_initial_user.py
alembic.ini
requirements.txt
.env.example
README.md
```
