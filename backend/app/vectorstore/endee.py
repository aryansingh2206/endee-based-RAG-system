from .base import VectorStore

class EndeeVectorStore(VectorStore):
    """
    Endee-backed vector store.

    NOTE:
    Runtime integration is intentionally abstracted due to
    Endee server availability and API contract constraints.
    """

    def __init__(self, host: str, api_key: str | None = None):
        self.host = host
        self.api_key = api_key

    def add_embeddings(self, texts, embeddings, metadata):
        raise NotImplementedError(
            "Endee runtime not available. "
            "This client is designed for drop-in replacement."
        )

    def similarity_search(self, query_embedding, top_k=5):
        raise NotImplementedError(
            "Endee runtime not available. "
            "This client is designed for drop-in replacement."
        )
