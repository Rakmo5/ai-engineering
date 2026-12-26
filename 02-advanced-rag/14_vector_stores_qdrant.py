"""
Lesson 14: Dense Embeddings & Vector Stores (Qdrant + Payload Filtering)
Assignment Guide: 02-advanced-rag/14_vector_stores_qdrant.md

Run:
    python 02-advanced-rag/14_vector_stores_qdrant.py
"""

import math
from qdrant_client import QdrantClient, models


# TODO Conceptual Comment (Step 4):
# 1. Why is Cosine similarity preferred over L2 distance for text embeddings?
# 2. Why must access-control metadata filtering happen INSIDE Qdrant instead of post-filtering in Python?


# TODO Step 1: Implement `simple_topic_embed(text: str) -> list[float]` (4-dim normalized vector)


# TODO Step 2: Implement `index_documents(client: QdrantClient, collection_name: str, docs: list[dict]) -> None`


# TODO Step 3: Implement `search_documents(client: QdrantClient, collection_name: str, query: str, department: str | None = None, limit: int = 3) -> list[dict]`


# TODO Step 4: Manually type `DOCS` and `if __name__ == "__main__":` from `14_vector_stores_qdrant.md`
