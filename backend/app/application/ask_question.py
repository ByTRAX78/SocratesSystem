"""Use case: Ask a question about the book."""

from __future__ import annotations

import logging

from app.config import MAX_CONTEXT_PAGES
from app.domain.models import Answer
from app.infrastructure.gemini_client import ask_gemini
from app.infrastructure.pdf_reader import PDFIndex

logger = logging.getLogger(__name__)


def ask_question(question: str, pdf_index: PDFIndex) -> Answer:
    """Orchestrate: search relevant pages → call Gemini → return answer."""

    relevant = pdf_index.search(question, top_k=MAX_CONTEXT_PAGES)

    if not relevant:
        return Answer(
            response=(
                "No encontré páginas relevantes en el libro para tu pregunta. "
                "¿Podrías reformularla o preguntar sobre otro tema de informática?"
            ),
            references=[],
            follow_up_question=None,
        )

    logger.info(
        "Found %d relevant pages for: '%s' → pages %s",
        len(relevant),
        question[:60],
        [p.page_number for p in relevant[:5]],
    )

    return ask_gemini(question, relevant)
