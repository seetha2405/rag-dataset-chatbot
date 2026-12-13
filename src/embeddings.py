"""Convert text to vectors with Sentence Transformers."""
from sentence_transformers import SentenceTransformer

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


class Embedder:
    def __init__(self, model_name: str = MODEL_NAME):
        self.model = SentenceTransformer(model_name)

    def encode(self, texts: list[str]):
        # Normalised vectors make inner product equal to cosine similarity.
        return self.model.encode(texts, normalize_embeddings=True, convert_to_numpy=True).astype("float32")
