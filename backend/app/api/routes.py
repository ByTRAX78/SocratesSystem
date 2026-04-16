"""FastAPI routes."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException, Request

from app.domain.models import Answer, Question
from app.application.ask_question import ask_question

router = APIRouter(prefix="/api")


@router.post("/ask", response_model=Answer)
async def post_ask(body: Question, request: Request) -> Answer:
    pdf_index = request.app.state.pdf_index
    try:
        return ask_question(body.text, pdf_index)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.get("/health")
async def health() -> dict:
    return {"status": "ok"}
