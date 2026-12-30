
from fastapi import FastAPI

from app.core.config import settings
from app.api.documents import router as documents_router
from app.api.retrieval import router as retrieval_router

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION
)

# Register API routers
app.include_router(documents_router)
app.include_router(retrieval_router)


@app.get("/")
async def root():
    return {
        "message": "Welcome to DataMind",
        "version": settings.VERSION
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
