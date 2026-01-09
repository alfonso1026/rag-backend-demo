# RAG Backend Demo (FastAPI + FAISS)

Mini-proyecto para demostrar integración de IA generativa en un backend:
- Ingesta de documentos (chunking)
- Indexación vectorial con FAISS
- Búsqueda semántica (/search)
- Preguntas con RAG + LLM (/ask)

## Stack
- Python + FastAPI
- FAISS (vector search)
- OpenAI API (opcional, con modo demo si no hay API key)

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
