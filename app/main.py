from fastapi import FastAPI

app = FastAPI(title="RAG Backend Demo", version="1.0")

@app.get("/health")
def health():
    return {"status": "ok"}
