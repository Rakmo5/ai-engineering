# Assignment 12: Document Ingestion & Layout-Aware PDF Extraction

* **Target file to edit:** `02-advanced-rag/12_pdf_ingestion.py`
* **Video Reference:** [Python RAG Tutorial (with Local LLMs): AI For Your PDFs](https://www.youtube.com/watch?v=2TJxpyO3ei4) *(Watch the first ~20 mins on document loading & metadata; skip local Ollama install if already familiar)*
* **Official Docs:** [LlamaIndex Loading Documents & Nodes](https://docs.llamaindex.ai/en/stable/module_guides/loading/documents_and_nodes/)
* **Run command:** `python 02-advanced-rag/12_pdf_ingestion.py`
* **Goal:** Master why **naive `pypdf` extraction breaks RAG** (garbling 2-column layouts and destroying tables) and build a layout-aware **PyMuPDF (`fitz`) Ingestion Pipeline** that creates a synthetic 2-column + table PDF, extracts structured Markdown blocks with rich metadata, and preserves reading order.

---

## 1. Why Naive PDF Parsing Ruins RAG (Read First!)

**"Garbage In, Garbage Out."** 80% of RAG failures happen *before* embeddings or LLMs—during document parsing:
1. **2-Column Scrambling:** Naive extractors read straight across the page (`Left Col Line 1 + Right Col Line 1`), fusing unrelated sentences into gibberish.
2. **Table Destruction:** Turning a pricing/metric table into flat space-separated text destroys row/column relationships.
3. **Missing Metadata:** A chunk without `{"source": ..., "page": ..., "section": ...}` cannot produce verifiable citations or pass access-control filters.

### Worked Example (`fitz` / PyMuPDF Block Extraction — already installed!)
```python
import fitz  # PyMuPDF

doc = fitz.open("sample.pdf")
for page_num, page in enumerate(doc, start=1):
    # "blocks" returns (x0, y0, x1, y1, text, block_no, block_type)
    # Using bounding-box coordinates (x0, y0) lets you sort columns cleanly!
    blocks = page.get_text("blocks")
    text_blocks = [b for b in blocks if b[6] == 0 and b[4].strip()]
    print(f"Page {page_num} blocks:", len(text_blocks))
```

---

## 2. Your Step-by-Step Milestones

Open `02-advanced-rag/12_pdf_ingestion.py` and build:

### Step 1: `DocumentNode` Pydantic Contract
* `doc_id: str`
* `page_number: int` (`ge=1`)
* `column: str` (`"left"` or `"right"` or `"full"`)
* `content: str` (`min_length=1`)
* `metadata: dict[str, str | int]`

### Step 2: Helper `create_sample_two_column_pdf(pdf_path: str)`
Write a small PyMuPDF helper that generates a 1-page PDF (`02-advanced-rag/sample_2col.pdf`) with:
* Left column (`x0=40, y0=60`): 2 paragraphs about **RAG Retrieval**.
* Right column (`x0=320, y0=60`): 2 paragraphs about **Agent Guardrails**.
*(That way you can test layout reading order on your own machine with zero external downloads!)*

### Step 3: Layout-Aware Extractor `ingest_pdf_layout_aware(pdf_path: str) -> list[DocumentNode]`
* Open `pdf_path` with `fitz.open(pdf_path)`.
* For each page (`enumerate(doc, start=1)`):
  * Find midpoint `mid_x = page.rect.width / 2`.
  * Extract `blocks = page.get_text("blocks")`, keeping only text blocks (`b[6] == 0` and non-empty `b[4].strip()`).
  * Separate into **left column** (`b[0] < mid_x`) sorted top-to-bottom (`b[1]`), followed by **right column** (`b[0] >= mid_x`) sorted top-to-bottom (`b[1]`).
  * Convert each block into a `DocumentNode(...)` with `doc_id`, `page_number`, `column`, cleaned `content`, and `metadata={"source": pdf_path, "page": page_num, "column": col}`.

### Step 4: Manually Type the `if __name__ == "__main__":` Test Driver

```python
if __name__ == "__main__":
    sample_pdf = "02-advanced-rag/sample_2col.pdf"
    create_sample_two_column_pdf(sample_pdf)

    nodes = ingest_pdf_layout_aware(sample_pdf)
    print(f"Extracted {len(nodes)} layout-aware DocumentNodes:\n")
    for idx, node in enumerate(nodes, start=1):
        print(f"[{idx}] Page {node.page_number} ({node.column}): {node.content[:70]}...")
        assert node.metadata["page"] == 1

    # Verify reading order: all left-column nodes must appear BEFORE right-column nodes!
    cols = [n.column for n in nodes]
    assert cols.index("right") > max(i for i, c in enumerate(cols) if c == "left")
    print("\nReading order verified: Left column completely read before Right column!")
```

### Conceptual Comment (2 Lines at Top of File)
1. Why does naive text extraction fail on 2-column research papers and financial tables?
2. Why attach `metadata` (`source`, `page`, `section`) to every chunk *during ingestion* instead of later?
