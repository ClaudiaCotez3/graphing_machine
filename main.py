from fastapi import FastAPI
from core.config import settings
from controllers.users import router as users_router

app = FastAPI(title=settings.PROJECT_NAME)

@app.get("/health", tags=["health"])
def health():
    return {"status": "ok"}

app.include_router(users_router)
