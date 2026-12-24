"""
Lesson 12: Document Ingestion & Layout-Aware PDF Extraction
Assignment Guide: 02-advanced-rag/12_pdf_ingestion.md

Run:
    python 02-advanced-rag/12_pdf_ingestion.py
"""

# FIX 1: Removed `from __future__ import annotations` (must be at top of file if used; not needed on Python 3.14)
#        and removed `from llama_index.core.schema import DocumentNode` (we define our own `DocumentNode` below).
from typing import Literal
import fitz  # PyMuPDF
from pydantic import BaseModel, Field


# Conceptual Comments (Step 4):
# 1. Why does naive text extraction fail on 2-column research papers and financial tables?
#    Naive extractors read straight left-to-right across the entire page width, fusing unrelated
#    left-column and right-column sentences into gibberish and breaking table row/column alignment.
# 2. Why attach metadata (source, page, section) to every chunk during ingestion instead of later?
#    For exact source citations in final answers and fast pre-filtering (e.g., filtering by
#    department, document, or access tier before vector similarity runs).


# Step 1: Define `DocumentNode(BaseModel)`
class DocumentNode(BaseModel):
    doc_id: str
    page_number: int = Field(ge=1)
    # FIX 2: `"left" or "right" or "full"` evaluates in Python to the single string `"left"`,
    #        making `"left"` the default value instead of restricting allowed values!
    #        Use `Literal["left", "right", "full"]` to enforce the 3 allowed options.
    column: Literal["left", "right", "full"]
    content: str = Field(min_length=1)
    metadata: dict[str, str | int]


# Step 2: Implement `create_sample_two_column_pdf(pdf_path: str) -> None`
def create_sample_two_column_pdf(pdf_path: str) -> None:
    doc = fitz.open()
    page = doc.new_page(width=600, height=800)

    left_col = [
        "RAG Retrieval: Retrieval-Augmented Generation combines a vector store with an LLM. At query time, the system embeds the user question, retrieves the top-k most similar chunks from the corpus, and injects them into the prompt as grounded context.",
        "Chunking strategy matters: fixed-size splits can break sentences mid-way, while layout-aware chunking respects paragraph and section boundaries. For multi-column PDFs, reading-order detection is essential before chunking to avoid interleaving unrelated text.",
    ]

    right_col = [
        "Agent Guardrails: Guardrails constrain what an autonomous agent can do. They include input validation (rejecting prompt injection), output filters (blocking PII or harmful content), and tool-use policies that limit which APIs an agent may call.",
        "Layered guardrails combine static rules with dynamic checks: a pre-call policy engine validates intent, a runtime monitor tracks token budgets and latency, and a post-call auditor logs actions for compliance review.",
    ]

    # Left column
    y = 60
    for para in left_col:
        rect = fitz.Rect(40, y, 280, y + 200)
        page.insert_textbox(rect, para, fontsize=10, fontname="helv")
        y += 210

    # Right column
    y = 60
    for para in right_col:
        rect = fitz.Rect(320, y, 560, y + 200)
        page.insert_textbox(rect, para, fontsize=10, fontname="helv")
        y += 210

    doc.save(pdf_path)
    doc.close()


# Step 3: Layout-aware extractor sorting left-column blocks top-to-bottom BEFORE right-column blocks
def ingest_pdf_layout_aware(pdf_path: str) -> list[DocumentNode]:
    # FIX 3: `fitz.open()` takes `pdf_path` positionally (no `__path__=` keyword parameter).
    doc = fitz.open(pdf_path)
    nodes: list[DocumentNode] = []

    for page_num, page in enumerate(doc, start=1):
        mid_x = page.rect.width / 2
        blocks = [
            b for b in page.get_text("blocks")
            if b[6] == 0 and b[4].strip()
        ]

        left = sorted((b for b in blocks if b[0] < mid_x), key=lambda b: b[1])
        right = sorted((b for b in blocks if b[0] >= mid_x), key=lambda b: b[1])

        for col, col_blocks in (("left", left), ("right", right)):
            for b in col_blocks:
                content = b[4].strip()
                # FIX 4: Passed exact `DocumentNode` fields (`page_number`, `column`, `content`)
                #        instead of `text=content` (which belongs to LlamaIndex, not our model).
                node = DocumentNode(
                    doc_id=pdf_path,
                    page_number=page_num,
                    column=col,
                    content=content,
                    metadata={
                        "source": pdf_path,
                        "page": page_num,
                        "column": col,
                    },
                )
                nodes.append(node)
    doc.close()
    return nodes


# Step 4: Test Driver
if __name__ == "__main__":
    sample_pdf = "02-advanced-rag/sample_2col.pdf"
    create_sample_two_column_pdf(sample_pdf)

    nodes = ingest_pdf_layout_aware(sample_pdf)
    print(f"Extracted {len(nodes)} layout-aware DocumentNodes:\n")
    for idx, node in enumerate(nodes, start=1):
        print(f"[{idx}] Page {node.page_number} ({node.column}): {node.content[:70]}...")
        assert node.metadata["page"] == 1

    # FIX 5: Fixed typo `n.columne` -> `n.column`.
    cols = [n.column for n in nodes]
    assert cols.index("right") > max(i for i, c in enumerate(cols) if c == "left")
    print("\nReading order verified: Left column completely read before Right column!")
