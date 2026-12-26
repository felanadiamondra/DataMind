
from app.services.document_loader import ExtractedSection
from app.services.chunker import TextChunker
from app.services.embedding_service import EmbeddingService
from app.services.vector_store import VectorStore


# 1. Prepare sample document content
section = ExtractedSection(
    document_name="company_policy.pdf",
    source_type="pdf",
    content="""
    Employees must submit their leave requests
    to the Human Resources department.

    Annual leave must be approved by the manager.

    Employees should submit requests at least
    five working days in advance.
    """ * 10,
    metadata={"page_number": 1}
)


# 2. Split the content into chunks
chunker = TextChunker(
    chunk_size=200,
    overlap=30
)

chunks = chunker.create_chunks([section])

print("Generated chunks:", len(chunks))


# 3. Generate embeddings
embedding_service = EmbeddingService()

texts = [chunk.content for chunk in chunks]

embeddings = embedding_service.generate_embeddings(texts)

print("Generated embeddings:", len(embeddings))


# 4. Connect to Supabase
vector_store = VectorStore()


# 5. Save the document
document = vector_store.save_document(
    filename="company_policy.pdf",
    file_type="pdf"
)

document_id = document["id"]

print("Saved document:", document_id)


# 6. Save its chunks and embeddings
saved_chunks = vector_store.save_chunks(
    document_id=document_id,
    chunks=chunks,
    embeddings=embeddings
)

print("Saved chunks:", len(saved_chunks))


# 7. Search using a question
question = "How many days in advance should leave be requested?"

query_embedding = embedding_service.generate_embedding(question)

results = vector_store.search_similar_chunks(
    query_embedding=query_embedding,
    match_count=3
)


# 8. Display results
print("\nRelevant document sections:")

for result in results:

    print("\n----------------------------")
    print("Similarity:", result["similarity"])
    print("Content:", result["content"])
    print("Metadata:", result["metadata"])
