from fastapi import APIRouter
from pydantic import BaseModel

from app.core.embeddings import EmbeddingModel
from app.vectorstore.mock import MockVectorStore
from app.rag.pipeline import generate_answer
from app.ingestion.ingest import ingest_documents

router = APIRouter()

# ---- App-level state (loaded once) ----
embedder = EmbeddingModel()
store = MockVectorStore()

# Ingest documents at startup
chunks, embeddings, metadata = ingest_documents(
    "data/documents", embedder
)
store.add_embeddings(chunks, embeddings, metadata)


# ---- Request / Response Schemas ----
class QueryRequest(BaseModel):
    question: str
    top_k: int = 3


class QueryResponse(BaseModel):
    question: str
    answer: str
    sources: list[str]


# ---- Endpoint ----
@router.post("/query", response_model=QueryResponse)
def query_rag(request: QueryRequest):
    query_embedding = embedder.embed_query(request.question)

    retrieved = store.similarity_search(
        query_embedding, top_k=request.top_k
    )

    answer = generate_answer(request.question, retrieved)

    sources = [chunk for chunk, _ in retrieved]

    return QueryResponse(
        question=request.question,
        answer=answer,
        sources=sources
    )
