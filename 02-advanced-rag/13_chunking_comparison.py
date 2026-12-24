"""
Lesson 13: Chunking Strategies — Fixed, Recursive & Parent-Child
Assignment Guide: 02-advanced-rag/13_chunking_comparison.md

Run:
    python 02-advanced-rag/13_chunking_comparison.py
"""


# TODO Conceptual Comment (Step 4):
# 1. Why does recursive_chunk outperform fixed_chunk on structured legal/technical docs?
# 2. Why does Parent-Child chunking improve both retrieval precision and LLM answer completeness?


# TODO Step 1: Implement `fixed_chunk(text: str, chunk_size: int = 180, overlap: int = 30) -> list[str]`


# TODO Step 2: Implement `recursive_chunk(text: str, chunk_size: int = 180, separators: tuple[str, ...] = ("\n\n", "\n", ". ", " ")) -> list[str]`


# TODO Step 3: Implement `build_parent_child_index(text: str, parent_size: int = 400, child_size: int = 140) -> dict`


# TODO Step 4: Manually type `SAMPLE_LEGAL_DOC` and `if __name__ == "__main__":` from `13_chunking_comparison.md`
