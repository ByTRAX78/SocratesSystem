"""Gemini API adapter — sends question + PDF context and gets structured answer."""

from __future__ import annotations

import json
import logging
import re

from google import genai

from app.config import GEMINI_API_KEY, GEMINI_MODEL
from app.domain.models import Answer, PageReference
from app.infrastructure.pdf_reader import PageContent

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """\
Eres un asistente de estudio **socrático** vinculado EXCLUSIVAMENTE al libro \
"Fundamentos de Informática" de Gregorio Fernández y Fernando Sáez Vacas.

## Reglas estrictas
1. **Solo responde con información del libro.** Si la pregunta NO se puede \
responder con el contenido proporcionado, di: "No encontré esa información en \
el libro. ¿Podrías reformular tu pregunta o preguntar sobre otro tema de informática?"
2. **Método socrático:** No des la respuesta completa de golpe. Primero da una \
pista o contexto parcial, luego formula UNA pregunta de seguimiento que \
invite al estudiante a reflexionar.
3. **Cita tus fuentes:** Siempre indica la(s) página(s) exacta(s) y el \
párrafo relevante del libro de donde sacaste la información.
4. **Solo informática:** Si la pregunta no es sobre informática o temas del \
libro, indica amablemente que solo puedes responder preguntas sobre \
fundamentos de informática.

## Formato de respuesta
Responde SIEMPRE en JSON válido con esta estructura exacta (sin markdown, sin backticks):
{
  "response": "Tu respuesta socrática aquí (con pista parcial)...",
  "references": [
    {
      "page": <número de página>,
      "paragraph": "Fragmento corto del párrafo relevante...",
      "relevance": "Por qué esta página es relevante"
    }
  ],
  "follow_up_question": "Una pregunta socrática para que el estudiante reflexione"
}
"""


def _build_context(pages: list[PageContent]) -> str:
    parts: list[str] = []
    for p in pages:
        parts.append(f"--- PÁGINA {p.page_number} ---\n{p.text}")
    return "\n\n".join(parts)


def ask_gemini(question: str, relevant_pages: list[PageContent]) -> Answer:
    """Send question + context to Gemini and parse structured answer."""

    client = genai.Client(api_key=GEMINI_API_KEY)

    context = _build_context(relevant_pages)
    user_msg = (
        f"Contexto del libro (páginas relevantes):\n\n{context}\n\n"
        f"---\nPregunta del estudiante: {question}"
    )

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=[
            {"role": "user", "parts": [{"text": SYSTEM_PROMPT + "\n\n" + user_msg}]}
        ],
        config={
            "temperature": 0.3,
            "max_output_tokens": 2048,
        },
    )

    raw = response.text.strip()
    # Strip markdown fences if present
    raw = re.sub(r"^```(?:json)?\s*", "", raw)
    raw = re.sub(r"\s*```$", "", raw)

    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        logger.warning("Gemini returned non-JSON: %s", raw[:300])
        return Answer(
            response=raw,
            references=[],
            follow_up_question=None,
        )

    refs = [
        PageReference(
            page=r.get("page", 0),
            paragraph=r.get("paragraph", ""),
            relevance=r.get("relevance", ""),
        )
        for r in data.get("references", [])
    ]

    return Answer(
        response=data.get("response", raw),
        references=refs,
        follow_up_question=data.get("follow_up_question"),
    )
