"""
Lesson 13: Chunking Strategies — Fixed, Recursive & Parent-Child
Assignment Guide: 02-advanced-rag/13_chunking_comparison.md

Run:
    python 02-advanced-rag/13_chunking_comparison.py
"""


# Conceptual Comments (Step 4):
# 1. Why does recursive_chunk outperform fixed_chunk on structured legal/technical docs?
#    Recursive chunking splits along natural hierarchy boundaries (\n\n -> \n -> ". " -> " "),
#    preserving complete paragraphs and clauses instead of slicing mid-sentence.
# 2. Why does Parent-Child chunking improve both retrieval precision and LLM answer completeness?
#    You index small child chunks (sharp vector similarity without topic dilution), and when a child
#    matches, you return its larger parent chunk (full surrounding context, e.g., entity names + rules).


# Step 1: Fixed-size chunking with overlap
def fixed_chunk(text: str, chunk_size: int = 180, overlap: int = 30) -> list[str]:
    # FIX 1: Inverted guard — raise ValueError only when condition is VIOLATED (`not (...)`).
    if not (chunk_size > overlap >= 0):
        raise ValueError("Required: chunk_size > overlap >= 0")
    step = chunk_size - overlap
    chunks: list[str] = []
    for start in range(0, len(text), step):
        chunk = text[start : start + chunk_size].strip()
        # FIX 2: Typo `chunk.aappend(chunk)` -> `chunks.append(chunk)` on the list!
        if chunk:
            chunks.append(chunk)
    return chunks


# Step 2: Recursive character splitting
def recursive_chunk(
    text: str,
    chunk_size: int = 180,
    # FIX 3: Spelling `seperators` -> `separators` to match spec & keyword callers.
    separators: tuple[str, ...] = ("\n\n", "\n", ". ", " "),
) -> list[str]:
    text = text.strip()
    if not text:
        return []
    if len(text) <= chunk_size:
        return [text]
    if not separators:
        # FIX 4: Added missing `return` before `fixed_chunk(...)`.
        return fixed_chunk(text, chunk_size, overlap=0)

    sep, *rest = separators
    rest_tuple = tuple(rest)

    parts = text.split(sep)
    pieces: list[str] = []
    for i, p in enumerate(parts):
        piece = p + sep if i < len(parts) - 1 else p
        if not piece.strip():
            continue
        if len(piece) <= chunk_size:
            pieces.append(piece)
        else:
            pieces.extend(recursive_chunk(piece, chunk_size, rest_tuple))

    chunks: list[str] = []
    current = ""
    for p in pieces:
        if current and len(current) + len(p) > chunk_size:
            chunks.append(current.strip())
            current = p
        else:
            current += p
    if current.strip():
        chunks.append(current.strip())
    return chunks


# Step 3: Parent-Child (Small-to-Big) index builder
def build_parent_child_index(
    text: str, parent_size: int = 400, child_size: int = 140
) -> dict:
    parent_chunks = recursive_chunk(text, chunk_size=parent_size)
    parents: dict[str, str] = {}
    children: list[dict[str, str]] = []

    for p_idx, parent_text in enumerate(parent_chunks, start=1):
        parent_id = f"p{p_idx}"
        parents[parent_id] = parent_text
        child_chunks = recursive_chunk(parent_text, chunk_size=child_size)
        for c_idx, child_text in enumerate(child_chunks, start=1):
            children.append(
                {
                    "child_id": f"{parent_id}_c{c_idx}",
                    "parent_id": parent_id,
                    "text": child_text,
                }
            )
    return {"parents": parents, "children": children}


# Step 4: Comparison Driver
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
    print(
        f"\nParent-Child Index: {len(index['parents'])} parents -> {len(index['children'])} searchable children"
    )
    hit = next(c for c in index["children"] if "thirty (30) days" in c["text"])
    print("Matched child:", repr(hit["text"]))
    print("Returned parent context:", repr(index["parents"][hit["parent_id"]]))
