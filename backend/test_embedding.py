
from app.services.embedding_service import EmbeddingService
from sentence_transformers import util


service = EmbeddingService()

texts = [
    "Comment réinitialiser mon mot de passe ?",
    "Comment modifier mon mot de passe ?",
    "Quelle est la capitale de Madagascar ?"
]

embeddings = service.generate_embeddings(texts)

print("Embedding dimension:", service.get_embedding_dimension())

print("Number of embeddings:", len(embeddings))

print("First vector length:", len(embeddings[0]))


# Compare semantic similarity
similarity_1 = util.cos_sim(
    embeddings[0],
    embeddings[1]
)

similarity_2 = util.cos_sim(
    embeddings[0],
    embeddings[2]
)

print("\nSimilarity between related sentences:")
print(similarity_1.item())

print("\nSimilarity between unrelated sentences:")
print(similarity_2.item())
