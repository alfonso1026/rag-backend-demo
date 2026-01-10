# RAG Backend Demo (FastAPI + FAISS + OpenAI)

Mini‑proyecto **nivel profesional** para demostrar cómo integrar **IA generativa** en un backend real usando el patrón **RAG (Retrieval‑Augmented Generation)**.

Diseñado para **portafolio técnico y entrevistas**, orientado a perfiles **Backend / Automation Engineer con proyección a IA**.

---

## 🚀 ¿Qué demuestra este proyecto?

- Diseño de APIs backend con **FastAPI**
- Ingesta y procesamiento de documentos (chunking)
- Indexación vectorial local con **FAISS**
- Búsqueda semántica eficiente
- Implementación del patrón **RAG**
- Integración con **OpenAI Responses API**
- **Rate limiting** (SlowAPI) para proteger endpoints
- Endpoint **/ingest** protegido por token para reindexado (orquestación)
- Uso consciente de costos y control de contexto
- Buenas prácticas: `.env`, `.env.example`, `.gitignore`, respuestas UTF‑8

---

## 🧠 Arquitectura

```
Cliente
  ↓
FastAPI
  ↓
FAISS (búsqueda vectorial local)
  ↓
Constructor de contexto (top‑k chunks)
  ↓
OpenAI Responses API (LLM)
  ↓
Respuesta + fuentes (sources)
```

---

## 🔄 Flujo RAG

1. Los documentos se cargan desde `data/documents/`
2. Se dividen en fragmentos (chunks)
3. Se indexan vectores en FAISS (`storage/faiss.index` + `storage/meta.json`)
4. El usuario envía una pregunta
5. Se recuperan los fragmentos más relevantes (top‑k)
6. Se construye el contexto
7. El LLM genera una respuesta basada **solo en ese contexto**
8. Se devuelve `answer` + `sources`

---

## 📂 Estructura del proyecto

```
rag-backend-demo/
├── app/
│   ├── main.py        # Endpoints FastAPI + rate limiting + /ingest
│   ├── rag.py         # Búsqueda FAISS (vector search)
│   ├── ingest.py      # Pipeline de ingesta y reindex
│   ├── llm.py         # Integración OpenAI (Responses API)
│   └── __init__.py
├── data/
│   └── documents/     # Documentos de entrada (.txt)
├── storage/           # Índice FAISS + metadata (se genera; normalmente ignorado en git)
├── .env.example
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Requisitos

- Python 3.10+
- Virtualenv recomendado
- Clave de API de OpenAI (para `/ask`)

---

## 🔑 Variables de entorno

Crea un archivo `.env` basado en `.env.example` (NO se sube a git):

```env
OPENAI_API_KEY=tu_api_key_aqui
INGEST_TOKEN=un_token_seguro
```

---

## 📥 Ingesta de documentos

### Opción 1: CLI (local)
```bash
python -m app.ingest
```

### Opción 2: Endpoint PRO (recomendado)
```http
POST /ingest
```

Body:
```json
{ "token": "TU_INGEST_TOKEN" }
```

---

## ▶️ Ejecutar el backend

### Local (desarrollo)
```bash
uvicorn app.main:app --reload
```

### Cloud (Render/Railway) — usando PORT dinámico
```bash
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

---

## 📡 Endpoints

### Health check
```http
GET /health
```

### Búsqueda semántica
```http
POST /search
```
Ejemplo:
```json
{ "query": "procedimiento ante incidente operativo", "top_k": 4 }
```

### Preguntas con RAG + LLM
```http
POST /ask
```
Ejemplo:
```json
{ "question": "Cual es el procedimiento ante un incidente operativo?", "top_k": 2 }
```

Respuesta:
```json
{
  "answer": "…",
  "sources": ["politica_incidentes.txt", "faq_operaciones.txt"]
}
```

### Reindex PRO (orquestación)
```http
POST /ingest
```
> Protegido por `INGEST_TOKEN` y rate‑limited.

---

## 🛡️ Rate limiting

El proyecto usa **SlowAPI** para limitar:
- `/ask` (ej: 30/minute)
- `/search` (ej: 60/minute)
- `/ingest` (ej: 5/minute)

Esto simula un comportamiento más cercano a producción.

---

## 📊 Observabilidad y costos

- Modelo optimizado (`gpt‑4o‑mini`) + `max_output_tokens` para controlar gasto
- `top_k` limitado para controlar tamaño de contexto
- Logs visibles en OpenAI Platform (Responses API)

---

## 🧪 Estado del proyecto

✔ MVP funcional  
✔ Listo para entrevistas  
✔ Apto para portafolio profesional  
✔ Preparado para deploy (Render/Railway)  

---

## 🛣️ Roadmap (mejoras futuras)

- Dockerización (cuando Docker esté disponible localmente)
- Streaming de respuestas
- Autenticación/JWT
- Cache de embeddings
- Observabilidad (métricas + logging estructurado)
- Soporte multi‑LLM (OpenAI / Azure OpenAI)

---

## 👤 Autor

Proyecto de demostración técnica – **Backend + IA aplicada**.
