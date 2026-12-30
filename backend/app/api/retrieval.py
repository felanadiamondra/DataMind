
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.retrieval_service import RetrievalService


router = APIRouter(prefix="/api/retrieval", tags=["Retrieval"])

retrieval_service = RetrievalService()


class RetrievalRequest(BaseModel):
    question: str
    top_k: int = Field(default=5, ge=1, le=20)


@router.post("/search")
def search_documents(request: RetrievalRequest):

    try:
        results = retrieval_service.retrieve(
            question=request.question,
            top_k=request.top_k
        )

        context = retrieval_service.build_context(results)

        return {
            "question": request.question,
            "results_count": len(results),
            "results": results,
            "context": context
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
