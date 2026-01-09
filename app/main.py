from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from .rag import search
from starlette.responses import JSONResponse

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