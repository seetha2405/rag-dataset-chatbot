"""Top-k semantic search with a similarity threshold."""


def retrieve(question, documents, index, embedder, top_k=3, threshold=0.35):
    scores, ids = index.search(embedder.encode([question]), min(top_k, len(documents)))
    return [
        {**documents[i], "score": float(s)}
        for s, i in zip(scores[0], ids[0])
        if i != -1 and s >= threshold
    ]
