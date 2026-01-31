import numpy as np
from typing import List, Dict, Tuple
from .base import VectorStore

class MockVectorStore(VectorStore):
    def __init__(self):
        self.vectors = []

    def add_embeddings(
        self,
        texts: List[str],
        embeddings: List[List[float]],
        metadata: List[Dict]
    ):
        for text, emb, meta in zip(texts, embeddings, metadata):
            self.vectors.append(
                {
                    "embedding": np.array(emb),
                    "text": text,
                    "metadata": meta
                }
            )

    def similarity_search(
        self,
        query_embedding: List[float],
        top_k: int = 5
    ) -> List[Tuple[str, float]]:
        query = np.array(query_embedding)

        scores = []
        for item in self.vectors:
            vec = item["embedding"]
            score = np.dot(query, vec) / (
                np.linalg.norm(query) * np.linalg.norm(vec) + 1e-10
            )
            scores.append((item["text"], score))

        scores.sort(key=lambda x: x[1], reverse=True)
        return scores[:top_k]
