
from app.core.supabase import supabase


class VectorStore:

    def save_document(self, filename: str, file_type: str):

        result = supabase.table("documents").insert({
            "filename": filename,
            "file_type": file_type
        }).execute()

        return result.data[0]

    def save_chunks(
        self,
        document_id: str,
        chunks,
        embeddings
    ):

        if len(chunks) != len(embeddings):
            raise ValueError(
                "Each chunk must have one corresponding embedding."
            )

        if not chunks:
            return []

        records = []

        for chunk, embedding in zip(chunks, embeddings):

            if len(embedding) != 384:
                raise ValueError(
                    "Expected a 384-dimensional embedding."
                )

            records.append({
                "document_id": document_id,
                "content": chunk.content,
                "chunk_index": chunk.chunk_index,
                "metadata": chunk.metadata,
                "embedding": embedding
            })

        result = supabase.table(
            "document_chunks"
        ).insert(records).execute()

        return result.data

    def search_similar_chunks(
        self,
        query_embedding,
        match_count=5
    ):

        if len(query_embedding) != 384:
            raise ValueError(
                "Expected a 384-dimensional query embedding."
            )

        result = supabase.rpc(
            "match_document_chunks",
            {
                "query_embedding": query_embedding,
                "match_count": match_count
            }
        ).execute()

        return result.data
