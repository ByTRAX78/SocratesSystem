"""PDF reader adapter — extracts text per page and provides simple search."""

from __future__ import annotations

import re
import math
import logging
from dataclasses import dataclass, field

import fitz  # PyMuPDF

logger = logging.getLogger(__name__)


@dataclass
class PageContent:
    page_number: int        # 1-indexed (human-readable)
    text: str
    paragraphs: list[str]   # split by double-newline


@dataclass
class PDFIndex:
    """In-memory index of the PDF content."""

    pages: list[PageContent] = field(default_factory=list)
    _tf_idf: dict | None = field(default=None, repr=False)

    # ── public ──────────────────────────────────────────────

    def search(self, query: str, top_k: int = 20) -> list[PageContent]:
        """Return the top-k most relevant pages for *query* using TF-IDF."""
        if not self.pages:
            return []
        if self._tf_idf is None:
            self._build_index()

        tokens = _tokenize(query)
        scores: list[tuple[float, int]] = []

        for idx, page in enumerate(self.pages):
            score = 0.0
            for tok in tokens:
                score += self._tf_idf.get((idx, tok), 0.0)
            if score > 0:
                scores.append((score, idx))

        scores.sort(reverse=True)
        return [self.pages[idx] for _, idx in scores[:top_k]]

    # ── private ─────────────────────────────────────────────

    def _build_index(self) -> None:
        n = len(self.pages)
        # document frequency
        df: dict[str, int] = {}
        page_tokens: list[list[str]] = []

        for page in self.pages:
            tokens = _tokenize(page.text)
            page_tokens.append(tokens)
            for tok in set(tokens):
                df[tok] = df.get(tok, 0) + 1

        self._tf_idf = {}
        for idx, tokens in enumerate(page_tokens):
            tf: dict[str, int] = {}
            for t in tokens:
                tf[t] = tf.get(t, 0) + 1
            for t, count in tf.items():
                idf = math.log((n + 1) / (df.get(t, 0) + 1)) + 1
                self._tf_idf[(idx, t)] = count * idf


def _tokenize(text: str) -> list[str]:
    return re.findall(r"[a-záéíóúñü]+", text.lower())


def load_pdf(path: str) -> PDFIndex:
    """Load a PDF and return an indexed structure."""
    logger.info("Loading PDF: %s", path)
    doc = fitz.open(path)
    pages: list[PageContent] = []

    for i, page in enumerate(doc):
        raw = page.get_text()
        paragraphs = [p.strip() for p in re.split(r"\n{2,}", raw) if p.strip()]
        pages.append(PageContent(
            page_number=i + 1,
            text=raw,
            paragraphs=paragraphs,
        ))

    logger.info("Indexed %d pages", len(pages))
    index = PDFIndex(pages=pages)
    index._build_index()
    return index
