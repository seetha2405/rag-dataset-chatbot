"""Build, save and reuse a FAISS index."""
import hashlib
from pathlib import Path
import faiss

STORE = Path("storage")


def get_index(documents: list[dict], embedder):
    texts = [d["text"] for d in documents]
    # The file name changes when the data changes, so a stale index is never used.
    key = hashlib.sha256("\n".join(texts).encode()).hexdigest()[:16]
    path = STORE / f"{key}.faiss"
    if path.exists():
        return faiss.read_index(str(path))
    vectors = embedder.encode(texts)
    index = faiss.IndexFlatIP(vectors.shape[1])
    index.add(vectors)
    STORE.mkdir(exist_ok=True)
    faiss.write_index(index, str(path))
    return index
