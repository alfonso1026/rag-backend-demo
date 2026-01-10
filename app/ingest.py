import os, json, hashlib
import numpy as np
import faiss
from .config import DOCS_DIR, STORAGE_DIR, FAISS_INDEX_PATH, META_PATH

def read_documents():
    docs = []
    for fname in os.listdir(DOCS_DIR):
        if fname.lower().endswith(".txt"):
            path = os.path.join(DOCS_DIR, fname)
            with open(path, "r", encoding="utf-8-sig") as f:
                docs.append((fname, f.read()))
    return docs

def chunk_text(text: str, chunk_size: int = 400, overlap: int = 80):
    chunks = []
    i = 0
    while i < len(text):
        c = text[i:i+chunk_size].strip()
        if c:
            chunks.append(c)
        i += (chunk_size - overlap)
    return chunks

def mock_embed(text: str, dim: int = 384) -> np.ndarray:
    # Embedding determinístico (no IA real) para validar FAISS sin pagar
    h = hashlib.sha256(text.encode("utf-8")).digest()
    seed = int.from_bytes(h[:8], "little", signed=False)
    rng = np.random.default_rng(seed)
    v = rng.normal(size=(dim,)).astype("float32")
    # Normalizar (cosine)
    v /= (np.linalg.norm(v) + 1e-12)
    return v

def main():
    os.makedirs(STORAGE_DIR, exist_ok=True)
    docs = read_documents()
    if not docs:
        raise RuntimeError("No hay documentos .txt en data/documents")

    dim = 384
    vectors = []
    meta = {}
    idx = 0

    for fname, text in docs:
        text = text.replace("\ufeff", "")
        for ch in chunk_text(text):
            v = mock_embed(ch, dim=dim)
            vectors.append(v)
            meta[str(idx)] = {"text": ch, "source": fname}
            idx += 1

    vecs = np.vstack(vectors).astype("float32")
    faiss.normalize_L2(vecs)

    index = faiss.IndexFlatIP(dim)  # cosine via inner product + normalized
    index.add(vecs)

    faiss.write_index(index, FAISS_INDEX_PATH)
    with open(META_PATH, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

    print(f"OK: indexados {len(meta)} chunks")
    print(f"Index: {FAISS_INDEX_PATH}")
    print(f"Meta:  {META_PATH}")

if __name__ == "__main__":
    main()

def rebuild_index():
    # Reutiliza el flujo actual
    main()
