import json, os
import numpy as np
import faiss
from .config import FAISS_INDEX_PATH, META_PATH
from .ingest import mock_embed  # reutilizamos mock_embed

def load_index_and_meta():
    if not os.path.exists(FAISS_INDEX_PATH) or not os.path.exists(META_PATH):
        raise FileNotFoundError("Índice no encontrado. Ejecuta: python -m app.ingest")
    index = faiss.read_index(FAISS_INDEX_PATH)
    with open(META_PATH, "r", encoding="utf-8") as f:
        meta = json.load(f)
    return index, meta

def search(query: str, top_k: int = 4):
    index, meta = load_index_and_meta()
    qvec = mock_embed(query).reshape(1, -1).astype("float32")
    faiss.normalize_L2(qvec)
    D, I = index.search(qvec, top_k)

    results = []
    for score, idx in zip(D[0], I[0]):
        if idx == -1:
            continue
        item = meta[str(idx)]
        results.append({
            "score": float(score),
            "text": item["text"],
            "source": item["source"]
        })

    return results
