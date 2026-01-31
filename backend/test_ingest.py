from app.ingestion.ingest import ingest_documents

chunks, embeddings, metadata = ingest_documents("data/documents")

print("Chunks:", chunks)
print("Embedding dimension:", len(embeddings[0]))
