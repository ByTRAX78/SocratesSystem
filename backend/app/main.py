"""FastAPI application entry point."""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import PDF_PATH
from app.infrastructure.pdf_reader import load_pdf
from app.api.routes import router

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Load PDF index on startup."""
    logger.info("Loading PDF index...")
    app.state.pdf_index = load_pdf(PDF_PATH)
    logger.info("PDF index ready (%d pages)", len(app.state.pdf_index.pages))
    yield


app = FastAPI(
    title="Asistente Socrático — Fundamentos de Informática",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)
