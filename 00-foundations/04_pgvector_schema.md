# Assignment 04: PostgreSQL, Relational Data & `pgvector` Foundations

* **Target file to edit:** `00-foundations/04_pgvector_schema.sql`
* **Video Reference:** [Learn PostgreSQL Tutorial - Full Course for Beginners](https://www.youtube.com/watch?v=qw--VYLpxG4) *(Skip install; watch schema, primary/foreign keys, joins, and indexing concepts — or read the concise guide below first!)*
* **Official `pgvector` Reference:** [pgvector GitHub](https://github.com/pgvector/pgvector)
* **Goal:** Design a production PostgreSQL + `pgvector` schema for an AI Assistant that stores **conversation threads**, **messages**, and **embedded knowledge chunks** with fast vector similarity search.

---

## 1. Quick Syntax Reference (Read First!)

### Worked Example (Different Domain: `support_tickets` & `faq_embeddings`)
Look at how PostgreSQL combines **relational integrity (`FOREIGN KEY`, `B-Tree` indexes)** with **`pgvector` (`VECTOR(1536)` + `HNSW` index)** in one database:

```sql
-- Enable the pgvector extension once per database
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE users (
    id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email       TEXT UNIQUE NOT NULL,
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE support_tickets (
    id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id     UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    subject     TEXT NOT NULL,
    status      TEXT NOT NULL CHECK (status IN ('open', 'closed')),
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- B-Tree index speeds up: WHERE user_id = '...' ORDER BY created_at DESC
CREATE INDEX idx_tickets_user_created ON support_tickets (user_id, created_at DESC);

CREATE TABLE faq_embeddings (
    id          BIGSERIAL PRIMARY KEY,
    source_doc  TEXT NOT NULL,
    chunk_text  TEXT NOT NULL,
    embedding   VECTOR(1536) NOT NULL  -- matches OpenAI text-embedding-3-small
);

-- HNSW index enables fast Approximate Nearest Neighbor search using Cosine Distance (<=>)
CREATE INDEX idx_faq_hnsw ON faq_embeddings USING hnsw (embedding vector_cosine_ops);

-- Example Cosine Similarity query (1 - cosine_distance = cosine_similarity):
-- SELECT id, chunk_text, 1 - (embedding <=> $1::vector) AS similarity
-- FROM faq_embeddings
-- ORDER BY embedding <=> $1::vector
-- LIMIT 5;
```

---

## 2. Your Step-by-Step Milestones

Open `00-foundations/04_pgvector_schema.sql` and write the SQL for all 4 steps:

### Step 1: Enable Extension & Create `threads` Table
* Enable `vector` extension (`CREATE EXTENSION IF NOT EXISTS vector;`).
* Table `threads`:
  * `id`: `UUID PRIMARY KEY DEFAULT gen_random_uuid()`
  * `user_id`: `TEXT NOT NULL`
  * `title`: `TEXT NOT NULL`
  * `created_at`: `TIMESTAMPTZ NOT NULL DEFAULT NOW()`
* Add a B-Tree index on `(user_id, created_at DESC)` so fetching a user's recent chats is fast.

### Step 2: Create `messages` Table (One-to-Many with `threads`)
* Table `messages`:
  * `id`: `BIGSERIAL PRIMARY KEY`
  * `thread_id`: `UUID NOT NULL` referencing `threads(id)` with `ON DELETE CASCADE`
  * `role`: `TEXT NOT NULL` with a `CHECK` constraint allowing only `'user'`, `'assistant'`, `'system'`, or `'tool'`
  * `content`: `TEXT NOT NULL`
  * `token_count`: `INTEGER NOT NULL DEFAULT 0 CHECK (token_count >= 0)`
  * `created_at`: `TIMESTAMPTZ NOT NULL DEFAULT NOW()`
* Add a composite B-Tree index on `(thread_id, created_at ASC)` to load chat history in order.

### Step 3: Create `document_chunks` Table with `pgvector` Index
* Table `document_chunks`:
  * `id`: `BIGSERIAL PRIMARY KEY`
  * `doc_name`: `TEXT NOT NULL`
  * `chunk_index`: `INTEGER NOT NULL CHECK (chunk_index >= 0)`
  * `content`: `TEXT NOT NULL`
  * `metadata`: `JSONB NOT NULL DEFAULT '{}'::jsonb` *(for filtering by department, year, etc.)*
  * `embedding`: `VECTOR(1536) NOT NULL`
* Add an **HNSW** vector index using `vector_cosine_ops` on `embedding`.
* Add a **GIN** index on `metadata` (`USING gin (metadata)`) for fast JSONB metadata filtering.

### Step 4: Write a Top-5 Retrieval Query + 2-Line Conceptual Comment
* Write a commented `SELECT` query that fetches the **top 5 most similar chunks** from `document_chunks` filtered by `metadata->>'department' = 'engineering'`, ordered by cosine distance (`<=>`) to a query vector `$1::vector`.
* Answer in SQL comments (`--`):
  1. Why do we use `ON DELETE CASCADE` on `messages.thread_id`?
  2. Why add a `GIN` index on `metadata` alongside the `HNSW` index on `embedding`?
