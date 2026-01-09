# 🧠 RAG Backend Demo (FastAPI + FAISS + OpenAI)

Mini-proyecto backend para demostrar **integración práctica de IA generativa (RAG)** en un servicio productivo, con foco en **arquitectura, buenas prácticas y claridad operativa**.

> Proyecto orientado a **Backend / Automation Engineer** con proyección a **IA Engineer Jr–Mid**.

---

## 🎯 Objetivo del proyecto

Demostrar:
- Diseño de APIs backend modernas con **FastAPI**
- **Búsqueda semántica** usando embeddings + FAISS
- Integración opcional con **LLMs (OpenAI)** para respuestas con contexto (RAG)
- Buenas prácticas reales: `.env`, versionado, errores, fallback

---

## 🏗️ Arquitectura (alto nivel)

Cliente  
→ FastAPI (API REST)  
→ Search semántico (FAISS)  
→ LLM (OpenAI, opcional)

---

## 📁 Estructura del proyecto

```
rag-backend-demo/
│
├── app/
│   ├── main.py        # Endpoints FastAPI
│   ├── rag.py         # Búsqueda semántica (FAISS)
│   ├── ingest.py      # Ingesta + chunking
│   └── llm.py         # Integración OpenAI (opcional)
│
├── data/
│   └── documents/     # Documentos de ejemplo
│
├── storage/           # Índices FAISS (ignorado en git)
│
├── .env.example
├── requirements.txt
└── README.md
```

---

## ⚙️ Instalación y ejecución

### 1️⃣ Crear entorno virtual
```bash
python -m venv .venv
source .venv/bin/activate  # Linux / Mac
.\.venv\Scripts\Activate.ps1  # Windows
```

### 2️⃣ Instalar dependencias
```bash
pip install -r requirements.txt
```

### 3️⃣ Ingestar documentos
```bash
python -m app.ingest
```

### 4️⃣ Ejecutar API
```bash
uvicorn app.main:app --reload
```

---

## 🔌 Endpoints disponibles

### ✅ Health check
```http
GET /health
```

### 🔍 Search (búsqueda semántica)
```http
POST /search
```

```json
{
  "query": "procedimiento ante incidente operativo",
  "top_k": 3
}
```

---

### 🤖 Ask (RAG + LLM)
```http
POST /ask
```

```json
{
  "question": "¿Cuál es el procedimiento ante un incidente operativo?",
  "top_k": 2
}
```

---

## 🔐 Configuración OpenAI (opcional)

Crear archivo `.env`:
```env
OPENAI_API_KEY=sk-xxxx
```

El backend detecta automáticamente si la API Key existe y usa fallback si no.

---

## 🧠 Conceptos aplicados

- Retrieval-Augmented Generation (RAG)
- Chunking de documentos
- Embeddings semánticos
- Vector search con FAISS
- Arquitectura backend limpia
- Fallback y tolerancia a fallos

---

## 🚀 Roadmap

- Streaming de respuestas
- Autenticación JWT
- Métricas y logging
- Soporte multi-LLM

---

## 👨‍💻 Perfil objetivo

Backend / Automation Engineer  
IA Engineer Jr–Mid  

Proyecto enfocado en **uso realista de IA aplicada a backend**, sin sobreventa.
