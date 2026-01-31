from sklearn.feature_extraction.text import TfidfVectorizer
from typing import List

class EmbeddingModel:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            max_features=5000,
            ngram_range=(1, 2),
            stop_words="english"
        )
        self.is_fitted = False

    def embed_texts(self, texts: List[str]) -> List[List[float]]:
        vectors = self.vectorizer.fit_transform(texts)
        self.is_fitted = True
        return vectors.toarray().tolist()

    def embed_query(self, query: str) -> List[float]:
        if not self.is_fitted:
            raise RuntimeError("Embedding model not fitted yet")
        return self.vectorizer.transform([query]).toarray()[0].tolist()
