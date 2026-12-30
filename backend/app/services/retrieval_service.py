
from app.services.embedding_service import EmbeddingService
from app.services.vector_store import VectorStore


class RetrievalService:

    def __init__(self):
        self.embedding_service = EmbeddingService()
        self.vector_store = VectorStore()

    def retrieve(
        self,
        question: str,
        top_k: int = 5,
        min_similarity: float = 0.30
    ):

        if not question or not question.strip():
            raise ValueError("Question cannot be empty.")

        if top_k <= 0:
            raise ValueError("top_k must be positive.")

        if not -1 <= min_similarity <= 1:
            raise ValueError("Invalid similarity threshold.")

        # 1. Generate question embedding
        query_embedding = (
            self.embedding_service.generate_embedding(question)
        )

        # 2. Search Supabase
        results = self.vector_store.search_similar_chunks(
            query_embedding=query_embedding,
            match_count=top_k
        )

        # 3. Filter relevant results
        relevant_results = [
            result
            for result in results
            if result["similarity"] >= min_similarity
        ]

        # 4. Return structured retrieval results
        return [
            {
                "chunk_id": result["id"],
                "document_id": result["document_id"],
                "content": result["content"],
                "similarity": result["similarity"],
                "metadata": result["metadata"]
            }
            for result in relevant_results
        ]
    
    def build_context(self, retrieved_chunks):

        if not retrieved_chunks:
            return "No relevant information was found."

        context_parts = []

        for index, chunk in enumerate(retrieved_chunks, start=1):

            source = chunk["metadata"]

            source_information = ", ".join(
                f"{key}: {value}"
                for key, value in source.items()
            )

            context_parts.append(
                f"""
                SOURCE {index}
                Document ID: {chunk["document_id"]}
                Metadata: {source_information}
                Content:
                {chunk["content"]}
                """
            )

        return "\n\n".join(context_parts)
