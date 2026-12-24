
from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.document_loader import DocumentLoader

router = APIRouter(
    prefix="/api/documents",
    tags=["Documents"]
)

loader = DocumentLoader()

MAX_FILE_SIZE = 10 * 1024 * 1024


@router.post("/extract")
async def extract_document(
    file: UploadFile = File(...)
):

    try:
        content = await file.read()

        if not content:
            raise HTTPException(
                status_code=400,
                detail="The uploaded file is empty."
            )

        if len(content) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail="Maximum file size is 10 MB."
            )

        sections = loader.load(
            filename=file.filename or "document",
            file_bytes=content
        )

        if not sections:
            raise HTTPException(
                status_code=422,
                detail="No readable text was extracted."
            )

        return {
            "filename": file.filename,
            "total_sections": len(sections),
            "sections": [
                {
                    "content": section.content,
                    "source_type": section.source_type,
                    "metadata": section.metadata
                }
                for section in sections
            ]
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    finally:
        await file.close()
