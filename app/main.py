import os
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from .ingest import rebuild_index
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field
from .rag import search
from dotenv import load_dotenv
from starlette.responses import JSONResponse
from .llm import has_openai_key, generate_answer

load_dotenv()

app = FastAPI(title="RAG Backend Demo", version="1.0")
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

@app.get("/health")
def health():
    return {"status": "ok"}

class SearchRequest(BaseModel):
    query: str = Field(..., min_length=3, max_length=500)
    top_k: int = Field(default=4, ge=1, le=10)

@limiter.limit("60/minute")
@app.post("/search")
def search_route(request: Request, req: SearchRequest):
    try:
        payload = {"results": search(req.query, req.top_k)}
        return JSONResponse(content=payload, media_type="application/json; charset=utf-8")
    except FileNotFoundError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
class AskRequest(BaseModel):
    question: str = Field(..., min_length=3, max_length=500)
    top_k: int = Field(default=2, ge=1, le=10)

class IngestRequest(BaseModel):
    token: str

@limiter.limit("30/minute")
@app.post("/ask")
def ask_route(request: Request, req: AskRequest):
    try:
        results = search(req.question, min(req.top_k, 5))
    except FileNotFoundError:
        # Auto-reindex en cold start / reinicio de instancia
        rebuild_index()
        results = search(req.question, min(req.top_k, 5))

    sources = sorted(list({r["source"] for r in results})) if results else []

    if not results:
        payload = {"answer": "No tengo información suficiente en los documentos.", "sources": []}
        return JSONResponse(content=payload, media_type="application/json; charset=utf-8")

    context = "\n\n".join([r["text"] for r in results])

    if not has_openai_key():
        payload = {
            "answer": "Modo demo (sin API key): se recuperaron fuentes relevantes.",
            "sources": sources,
            "top_chunks": results
        }
        return JSONResponse(content=payload, media_type="application/json; charset=utf-8")

    try:
        answer = generate_answer(req.question, context)
    except RuntimeError as e:
        raise HTTPException(status_code=502, detail=str(e))

    payload = {"answer": answer, "sources": sources}
    return JSONResponse(content=payload, media_type="application/json; charset=utf-8")

@limiter.limit("5/minute")
@app.post("/ingest")
def ingest_route(request: Request, req: IngestRequest):
    expected = os.getenv("INGEST_TOKEN")

    if not expected or req.token != expected:
        raise HTTPException(status_code=401, detail="Unauthorized")

    try:
        rebuild_index()
        payload = {"status": "ok", "message": "Index rebuilt"}
        return JSONResponse(content=payload, media_type="application/json; charset=utf-8")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ingest failed: {str(e)}")
