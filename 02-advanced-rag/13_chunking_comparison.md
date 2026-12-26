# Assignment 13: Chunking Strategies — Fixed, Recursive & Parent-Child

* **Target file to edit:** `02-advanced-rag/13_chunking_comparison.py`
* **Primary Video (one of the best RAG videos ever made):** [The 5 Levels Of Text Splitting For Retrieval — Greg Kamradt](https://www.youtube.com/watch?v=8OJC21T2SL4) *(Watch Levels 1, 2 & 5)*
* **Official Docs:** [LangChain Text Splitters](https://python.langchain.com/docs/how_to/#text-splitters)
* **Run command:** `python 02-advanced-rag/13_chunking_comparison.py`
* **Goal:** Implement **Fixed-Size**, **Recursive Character**, and **Parent-Child (Small-to-Big)** chunking from scratch (zero black-box imports) and observe why Naive Fixed Chunking cuts clauses in half while Parent-Child gives you both crisp search and full context.

---

## 1. Core Concepts (Read First!)

1. **Level 1 — Fixed-Size Chunking (Naive):** Slices every `N` characters (`text[i : i + chunk_size]`). Cheap, **but** chops sentences and legal clauses right down the middle.
2. **Level 2 — Recursive Character Chunking (Production Default):** Tries splitting at the largest natural boundary first (`"\n\n"` paragraphs $\to$ `"\n"` lines $\to$ `". "` sentences $\to$ `" "` words), only breaking deeper when a piece still exceeds `chunk_size`, with `overlap` so boundary sentences aren't lost.
3. **Parent-Child (Small-to-Big Retrieval):**
   * **The Dilemma:** Small chunks (`200 chars`) give **sharp vector embeddings** (no topic dilution), while large chunks (`1000 chars`) give the **LLM enough surrounding context** to answer accurately.
   * **The Trick:** Index **small child chunks** in your vector store, each tagged with `parent_id`. At query time, match the **child**, then return its **full parent chunk** to the LLM!

---

## 2. Your Step-by-Step Milestones

Open `02-advanced-rag/13_chunking_comparison.py` and build:

### Step 1: `fixed_chunk(text: str, chunk_size: int = 180, overlap: int = 30) -> list[str]`
* Validate `chunk_size > overlap >= 0` (`raise ValueError` otherwise—prevent infinite loop!).
* Step through `text` with `step = chunk_size - overlap` and collect non-empty slices.

### Step 2: `recursive_chunk(text: str, chunk_size: int = 180, separators: tuple[str, ...] = ("\n\n", "\n", ". ", " ")) -> list[str]`
Write a clean recursive splitter:
* Base case: if `len(text.strip()) <= chunk_size`: return `[text.strip()]` (if non-empty).
* If `not separators`: fall back to `fixed_chunk(text, chunk_size, overlap=0)`.
* Otherwise pick `sep = separators[0]`, split `parts = text.split(sep)`:
  * Greedily merge consecutive `parts` into a `current` buffer as long as adding the next part stays `<= chunk_size`.
  * When `current` is full, save it and start a new buffer.
  * If a single `part` itself exceeds `chunk_size`, recursively call `recursive_chunk(part, chunk_size, separators[1:])`!

### Step 3: `build_parent_child_index(text: str, parent_size: int = 400, child_size: int = 140) -> dict`
* Create **Parent chunks** using `recursive_chunk(text, chunk_size=parent_size)`.
* For each parent (`parent_id = f"p{idx}"`), split it into **Child chunks** using `recursive_chunk(parent, chunk_size=child_size)`.
* Return `{"parents": {parent_id: parent_text, ...}, "children": [{"child_id": ..., "parent_id": ..., "text": ...}, ...]}`.

### Step 4: Manually Type the `if __name__ == "__main__":` Comparison Driver

```python
SAMPLE_LEGAL_DOC = """Section 1. Confidentiality Obligations.
The Receiving Party shall hold all Confidential Information in strict confidence. Disclosure to third parties is strictly prohibited without prior written consent from the Disclosing Party.

Section 2. Term and Termination.
This Agreement remains effective for three (3) years from the Effective Date. Either party may terminate this Agreement upon thirty (30) days written notice.

Section 3. Liability Cap.
In no event shall total liability exceed fees paid in the preceding twelve (12) months."""

if __name__ == "__main__":
    fixed = fixed_chunk(SAMPLE_LEGAL_DOC, chunk_size=160, overlap=20)
    recursive = recursive_chunk(SAMPLE_LEGAL_DOC, chunk_size=160)

    print(f"Fixed chunks ({len(fixed)}):")
    for i, c in enumerate(fixed, 1):
        print(f"  [{i}] {c!r}")

    print(f"\nRecursive chunks ({len(recursive)}):")
    for i, c in enumerate(recursive, 1):
        print(f"  [{i}] {c!r}")

    index = build_parent_child_index(SAMPLE_LEGAL_DOC, parent_size=260, child_size=120)
    print(f"\nParent-Child Index: {len(index['parents'])} parents -> {len(index['children'])} searchable children")
    # Simulate matching a small child chunk and expanding to its full parent context:
    hit = next(c for c in index["children"] if "thirty (30) days" in c["text"])
    print("Matched child:", repr(hit["text"]))
    print("Returned parent context:", repr(index["parents"][hit["parent_id"]]))
```

### Conceptual Comment (2 Lines at Top of File)
1. Why does `recursive_chunk` outperform `fixed_chunk` on structured legal/technical docs?
2. Why does Parent-Child chunking give better **retrieval precision** AND better **LLM answer completeness**?



---

<!-- Notes -->
# Notes

### Chunking 

1. Chunking should always be done cosidering the task we want to do it for , so we should always begin with asking what is the optimal way for me to pass the data for this task   


### Types of chunking
1. Character splitting : split text by fixed static character count with optional overlap, this is simple but barely useful 

2. Recursive character splitting: split the text by predefined seperatiors (its like regex) it preserves natural paragraphs (mostly used)

3. Document specific splitting : uses format aware rules and specialized parsers for different kind of documents 
.md : # or ## and stuff
json : dictionary values 
pdf : spacing

4. semantic splitting : uses text embeddings and distance thresholds between sentences group, useful when someone writes continuous essay with no proper seperators or structured doc

5. Agentic splitting: highly costly and time consuming , but its highquality .LLM decides the propositions and filters the info and creates the chunks on the go