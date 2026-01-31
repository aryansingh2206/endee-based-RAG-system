from app.ingestion.ingest import ingest_documents
from app.core.embeddings import EmbeddingModel
from app.vectorstore.mock import MockVectorStore
from app.rag.pipeline import generate_answer

# Setup
embedder = EmbeddingModel()
chunks, embeddings, metadata = ingest_documents(
    "data/documents", embedder
)

store = MockVectorStore()
store.add_embeddings(chunks, embeddings, metadata)

# Query
query = "Explain the CAP theorem"
query_embedding = embedder.embed_query(query)

retrieved = store.similarity_search(query_embedding, top_k=2)

answer = generate_answer(query, retrieved)
print(answer)
