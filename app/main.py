from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from .rag import search
from dotenv import load_dotenv
from starlette.responses import JSONResponse
from .llm import has_openai_key, generate_answer

load_dotenv()

app = FastAPI(title="RAG Backend Demo", version="1.0")

@app.get("/health")
def health():
    return {"status": "ok"}

class SearchRequest(BaseModel):
    query: str = Field(..., min_length=3, max_length=500)
    top_k: int = Field(default=4, ge=1, le=10)

@app.post("/search")
def search_route(req: SearchRequest):
    try:
        payload = {"results": search(req.query, req.top_k)}
        return JSONResponse(content=payload, media_type="application/json; charset=utf-8")
    except FileNotFoundError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
class AskRequest(BaseModel):
    question: str = Field(..., min_length=3, max_length=500)
    top_k: int = Field(default=2, ge=1, le=10)

@app.post("/ask")
def ask_route(req: AskRequest):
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
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Error llamando al LLM: {str(e)}")

    payload = {"answer": answer, "sources": sources}
    return JSONResponse(content=payload, media_type="application/json; charset=utf-8")

