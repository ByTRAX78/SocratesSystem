"""Domain models for the Socratic study assistant."""

from pydantic import BaseModel


class PageReference(BaseModel):
    page: int
    paragraph: str
    relevance: str  # why this page is relevant


class Question(BaseModel):
    text: str


class Answer(BaseModel):
    response: str
    references: list[PageReference]
    follow_up_question: str | None = None  # Socratic method
