"""Connect the full RAG pipeline."""
from .data_loader import load_dataset
from .preprocessing import clean_data, make_documents
from .embeddings import Embedder
from .vector_store import get_index
from .retriever import retrieve
from .llm import generate_answer, FALLBACK


class Chatbot:
    def __init__(self, path: str = "data/college_faq.csv"):
        self.documents = make_documents(clean_data(load_dataset(path)))
        self.embedder = Embedder()
        self.index = get_index(self.documents, self.embedder)

    def ask(self, question: str, top_k: int = 3, threshold: float = 0.35) -> dict:
        records = retrieve(question, self.documents, self.index, self.embedder, top_k, threshold)
        if not records:  # nothing relevant: do not call the LLM at all
            return {"answer": FALLBACK, "sources": []}
        answer = generate_answer(question, records)
        return {"answer": answer, "sources": [] if answer == FALLBACK else records}
