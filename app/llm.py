import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def has_openai_key() -> bool:
    return bool(os.getenv("OPENAI_API_KEY"))

def generate_answer(question: str, context: str) -> str:
    try:
        response = client.responses.create(
            model="gpt-4o-mini",
            input=[
                {
                    "role": "system",
                    "content": (
                        "Eres un asistente para consultas internas. "
                        "Responde SOLO con la información del contexto. "
                        "Si no está en el contexto, responde exactamente: "
                        "'No tengo información suficiente en los documentos.'"
                    )
                },
                {
                    "role": "user",
                    "content": f"Contexto:\n{context}\n\nPregunta:\n{question}"
                }
            ],
            temperature=0.2,
            max_output_tokens=180,
        )
    except Exception as e:
        raise RuntimeError(f"LLM error: {str(e)}")
    return response.output_text.strip()

