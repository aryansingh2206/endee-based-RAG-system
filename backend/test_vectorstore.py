from app.ingestion.ingest import ingest_documents
from app.core.embeddings import EmbeddingModel
from app.vectorstore.mock import MockVectorStore

# Single shared embedder
embedder = EmbeddingModel()

# Ingest
chunks, embeddings, metadata = ingest_documents(
    "data/documents", embedder
)

# Vector store
store = MockVectorStore()
store.add_embeddings(chunks, embeddings, metadata)

# Query (same embedder!)
query_embedding = embedder.embed_query(
    "What is the CAP theorem?"
)

results = store.similarity_search(query_embedding, top_k=3)
print(results)
