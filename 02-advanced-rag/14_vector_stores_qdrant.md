# Assignment 14: Dense Embeddings & Vector Stores (`Qdrant` + Payload Filtering)

* **Target file to edit:** `02-advanced-rag/14_vector_stores_qdrant.py`
* **Primary Video:** [$0 Embeddings (OpenAI vs. free & open source)](https://www.youtube.com/watch?v=QdDoFfkVkcw)
* **Official Docs:** [Qdrant Concepts (Collections, Points, Distance, Filtering)](https://qdrant.tech/documentation/concepts/)
* **Run command:** `python 02-advanced-rag/14_vector_stores_qdrant.py`
* **Goal:** Master dense vector representation, **Cosine vs. Dot vs. Euclidean (L2)** distance, **HNSW** approximate nearest neighbor indexing, and **pre-filtering by metadata payload** (access control / department isolation) using `QdrantClient(":memory:")`.

---

## 1. Core Concepts (Read First!)

1. **Dense Embeddings:** Map text into a fixed-size float vector (e.g., `384` or `1536` dims) where **semantically similar sentences point in similar directions** (`"auth token expired"` is close to `"JWT timeout"` even with zero overlapping words).
2. **Distance Metrics:**
   * **Cosine Similarity:** Measures the **angle** between two vectors (ignores vector length/magnitude). Standard default for text embeddings.
   * **Dot Product:** Angle $\times$ magnitude (fastest when embeddings are already normalized to length 1).
   * **Euclidean (L2):** Straight-line distance between tips.
3. **Why HNSW (Hierarchical Navigable Small World) Graph?**  
   Comparing a query vector against 1,000,000 vectors one-by-one (**Brute Force / Flat Index**) is $O(N \cdot d)$ — too slow! HNSW builds a multi-layer skip-graph of vectors for **$O(\log N)$ Approximate Nearest Neighbor (ANN)** search in milliseconds.
4. **Access-Control Metadata Filtering (Huge RAG Security Rule!):**  
   Never retrieve top-5 globally and filter afterward (you might discard all 5 if they belong to HR/Admin!). Qdrant supports **Filtered HNSW** using `models.Filter(...)` so unauthorized chunks are excluded **during** vector search.

### Worked Example (`QdrantClient(":memory:")`)
```python
from qdrant_client import QdrantClient, models

client = QdrantClient(":memory:")
client.create_collection(
    collection_name="docs",
    vectors_config=models.VectorParams(size=4, distance=models.Distance.COSINE),
)

client.upsert(
    collection_name="docs",
    points=[
        models.PointStruct(id=1, vector=[0.9, 0.1, 0.0, 0.0], payload={"dept": "eng", "text": "Deploy guide"}),
        models.PointStruct(id=2, vector=[0.85, 0.15, 0.0, 0.0], payload={"dept": "hr", "text": "Salary bands"}),
    ],
)

# Filtered vector search (only "eng" docs!)
hits = client.query_points(
    collection_name="docs",
    query=[0.9, 0.1, 0.0, 0.0],
    query_filter=models.Filter(
        must=[models.FieldCondition(key="dept", match=models.MatchValue(value="eng"))]
    ),
    limit=3,
)
```

---

## 2. Your Step-by-Step Milestones

Open `02-advanced-rag/14_vector_stores_qdrant.py` and build:

### Step 1: Deterministic Mini-Embedder (`simple_topic_embed`)
*(So this runs in <1s with zero internet/API keys, we simulate a 4-dim semantic space: `[security, database, rag, billing]`!)*
Write `def simple_topic_embed(text: str) -> list[float]:`
* Lowercase `text`, score 4 dimensions by keyword hits (+ `0.05` baseline so no vector is all-zeros):
  * dim 0 (`security`): `"auth"`, `"jwt"`, `"token"`, `"password"`, `"rbac"`
  * dim 1 (`database`): `"sql"`, `"postgres"`, `"index"`, `"btree"`, `"acid"`
  * dim 2 (`rag`): `"chunk"`, `"vector"`, `"embedding"`, `"qdrant"`, `"bm25"`
  * dim 3 (`billing`): `"invoice"`, `"price"`, `"payment"`, `"stripe"`, `"cost"`
* Normalize the vector to unit length (`v / math.sqrt(sum(x*x for x in v))`) and return the `list[float]`.

### Step 2: Create Collection & Upsert Documents (`index_documents`)
Write `def index_documents(client: QdrantClient, collection_name: str, docs: list[dict]) -> None:`
* Create the collection with `size=4` and `distance=models.Distance.COSINE` (recreate if needed).
* Convert each doc (`{"id": ..., "text": ..., "department": ..., "clearance": ...}`) into `models.PointStruct(id=doc["id"], vector=simple_topic_embed(doc["text"]), payload=doc)` and upsert.

### Step 3: Filtered Vector Search (`search_documents`)
Write `def search_documents(client: QdrantClient, collection_name: str, query: str, department: str | None = None, limit: int = 3) -> list[dict]:`
* Embed `query` via `simple_topic_embed(query)`.
* If `department` is given, build `models.Filter(must=[models.FieldCondition(key="department", match=models.MatchValue(value=department))])`.
* Call `client.query_points(...)` and return `[{"id": p.id, "score": round(p.score, 4), "department": p.payload["department"], "text": p.payload["text"]} for p in res.points]`.

### Step 4: Manually Type the `if __name__ == "__main__":` Test Driver

```python
DOCS = [
    {"id": 1, "department": "engineering", "clearance": "public", "text": "Use BTree index on Postgres foreign keys for fast SQL queries."},
    {"id": 2, "department": "engineering", "clearance": "public", "text": "Chunk documents and store embedding vectors inside Qdrant."},
    {"id": 3, "department": "security",    "clearance": "restricted", "text": "Rotate JWT auth token keys every 30 days and enforce RBAC."},
    {"id": 4, "department": "finance",     "clearance": "restricted", "text": "Validate invoice price and Stripe payment idempotency keys."},
    {"id": 5, "department": "engineering", "clearance": "public", "text": "Auth middleware checks JWT token expiry before calling Postgres."},
]

if __name__ == "__main__":
    qdrant = QdrantClient(":memory:")
    index_documents(qdrant, "company_kb", DOCS)

    print("1. Unfiltered search for 'JWT token auth':")
    all_hits = search_documents(qdrant, "company_kb", "JWT token auth", department=None, limit=3)
    for h in all_hits:
        print(" ", h)
    assert any(h["department"] == "security" for h in all_hits)

    print("\n2. Filtered search (department='engineering' only — tenant isolation!):")
    eng_hits = search_documents(qdrant, "company_kb", "JWT token auth", department="engineering", limit=3)
    for h in eng_hits:
        print(" ", h)
        assert h["department"] == "engineering"
    print("\nVector search + metadata tenant isolation verified!")
```

### Conceptual Comment (2 Lines at Top of File)
1. Why is **Cosine** similarity preferred over Euclidean (L2) for text embeddings of varying document lengths?
2. Why must metadata access-control filtering happen **inside** the vector database query rather than filtering in Python *after* fetching top-5?
