from abc import ABC, abstractmethod
from typing import List, Dict, Tuple

class VectorStore(ABC):

    @abstractmethod
    def add_embeddings(
        self,
        texts: List[str],
        embeddings: List[List[float]],
        metadata: List[Dict]
    ):
        pass

    @abstractmethod
    def similarity_search(
        self,
        query_embedding: List[float],
        top_k: int
    ) -> List[Tuple[str, float]]:
        pass
