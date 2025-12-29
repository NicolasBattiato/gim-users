from fastapi import FastAPI
from app.api.routes import router
from app.core.config import settings

app = FastAPI(title=settings.PROJECT_NAME)

# Incluir las rutas de autenticación
app.include_router(router, prefix="/users", tags=["users"])

@app.get("/health")
def health_check():
    return {"status": "ok"}