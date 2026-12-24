from fastapi import FastAPI
from app.core.config import settings
from app.api.documents import router as documents_router

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION
)

app.include_router(documents_router)


@app.get("/")
async def root():
    return {
        "message": "Welcome to DataMind AI",
        "version": settings.VERSION
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}