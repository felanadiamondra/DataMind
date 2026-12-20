from fastapi import FastAPI
from app.core.config import settings

# Initialize the application
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="AI-powered document knowledge assistant"
)

# Http get point, define an asynchronous endpoint
@app.get("/")
async def root():
    return {
        "message": "Welcome to DataMind AI",
        "version": settings.VERSION
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "application": settings.PROJECT_NAME
    }