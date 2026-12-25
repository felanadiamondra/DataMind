
from app.services.chunker import TextChunker
from app.services.document_loader import ExtractedSection


sample_text = """
DataMind AI is a document assistant.
It supports PDF, Word and Excel files.
It uses embeddings to understand document content.
It retrieves relevant information to answer questions.
""" * 30

section = ExtractedSection(
    document_name="test_document.pdf",
    source_type="pdf",
    content=sample_text,
    metadata={"page_number": 1}
)

chunker = TextChunker(
    chunk_size=200,
    overlap=30
)

chunks = chunker.create_chunks([section])

print("Total chunks:", len(chunks))

for chunk in chunks:
    print("\n--------------------")
    print("Chunk:", chunk.chunk_index)
    print("Source:", chunk.document_name)
    print("Metadata:", chunk.metadata)
    print("Content:", chunk.content)
