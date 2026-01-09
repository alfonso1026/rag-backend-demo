import os
from openai import OpenAI

def has_openai_key() -> bool:
    return bool(os.getenv("OPENAI_API_KEY"))

def generate_answer(question: str, context: str) -> str:
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    prompt = f"""Eres un asistente para consultas internas.
Responde SOLO con la información del contexto. Si no está en el contexto, di:
"No tengo información suficiente en los documentos."

Contexto:
{context}

Pregunta: {question}
Respuesta:"""

    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        max_tokens=180,  # control de gasto
    )
    return resp.choices[0].message.content.strip()
