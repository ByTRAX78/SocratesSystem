"""Application configuration."""

import os


GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = "gemini-2.5-flash"
PDF_PATH = os.getenv("PDF_PATH", "/app/data/Fundamentos_de_informatica_copy.pdf")
MAX_CONTEXT_PAGES = 25  # max pages to send to Gemini per question
