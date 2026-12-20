"""
Lesson 12: Document Ingestion & Layout-Aware PDF Extraction
Assignment Guide: 02-advanced-rag/12_pdf_ingestion.md

Run:
    python 02-advanced-rag/12_pdf_ingestion.py
"""

import fitz  # PyMuPDF
from pydantic import BaseModel, Field


# TODO Conceptual Comment (Step 4):
# 1. Why does naive text extraction fail on 2-column research papers and financial tables?
# 2. Why attach metadata (source, page, section) to every chunk during ingestion instead of later?


# TODO Step 1: Define `DocumentNode(BaseModel)`


# TODO Step 2: Implement `create_sample_two_column_pdf(pdf_path: str) -> None` using `fitz.open()`
#             Hint: `page = doc.new_page()`, `page.insert_textbox(fitz.Rect(40, 60, 270, 300), "...")`


# TODO Step 3: Implement `ingest_pdf_layout_aware(pdf_path: str) -> list[DocumentNode]`
#             sorting left-column blocks top-to-bottom BEFORE right-column blocks


# TODO Step 4: Manually type the `if __name__ == "__main__":` driver from `12_pdf_ingestion.md`
