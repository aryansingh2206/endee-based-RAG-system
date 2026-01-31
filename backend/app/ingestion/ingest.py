# backend/app/ingestion/ingest.py
from .loader import load_documents
from .chunker import chunk_text
from app.core.embeddings import EmbeddingModel

def ingest_documents(data_dir: str, embedder: EmbeddingModel):
    raw_docs = load_documents(data_dir)
    chunks = []

    for doc in raw_docs:
        chunks.extend(chunk_text(doc))

    embeddings = embedder.embed_texts(chunks)
    metadata = [{"source": "interview_docs"} for _ in chunks]

    return chunks, embeddings, metadata
