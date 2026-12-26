
from dataclasses import dataclass
from app.services.document_loader import ExtractedSection


@dataclass
class DocumentChunk:
    document_name: str
    source_type: str
    content: str
    chunk_index: int
    metadata: dict


class TextChunker:

    def __init__(
        self,
        chunk_size: int = 1000,
        overlap: int = 150
    ):
        if chunk_size <= 0:
            raise ValueError("Chunk size must be positive.")

        if overlap < 0 or overlap >= chunk_size:
            raise ValueError(
                "Overlap must be non-negative "
                "and smaller than chunk size."
            )

        self.chunk_size = chunk_size
        self.overlap = overlap

    def split_text(self, text: str):

        text = text.strip()

        if not text:
            return []

        chunks = []
        start = 0

        while start < len(text):

            end = min(
                start + self.chunk_size,
                len(text)
            )

            # Prefer ending at a word boundary
            if end < len(text):
                boundary = text.rfind(
                    " ", start, end
                )

                if boundary > start + self.chunk_size * 0.8:
                    end = boundary

            chunk = text[start:end].strip()

            if chunk:
                chunks.append(chunk)

            if end >= len(text):
                break

            start = end - self.overlap

        return chunks

    
    def create_chunks(self, sections):

        results = []
        global_index = 0

        for section in sections:

            text_parts = self.split_text(section.content)

            for content in text_parts:

                results.append(
                    DocumentChunk(
                        document_name=section.document_name,
                        source_type=section.source_type,
                        content=content,
                        chunk_index=global_index,
                        metadata={
                            **section.metadata,
                            "chunk_index": global_index
                        }
                    )
                )

                global_index += 1

        return results
