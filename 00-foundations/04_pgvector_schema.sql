-- Lesson 4: PostgreSQL, Relational Data & pgvector Foundations
-- Assignment Guide: 00-foundations/04_pgvector_schema.md

-- Conceptual Comment (Step 4):
-- 1. Why use ON DELETE CASCADE on messages.thread_id?
--    If we don't use CASCADE when deleting a thread, its messages become orphans
--    and we would need to clean up or delete them manually (or hit FK errors).
-- 2. Why pair a GIN index on JSONB metadata with an HNSW index on embedding?
--    So we can filter efficiently by exact metadata labels/tags (GIN) alongside
--    semantic vector similarity search (HNSW).


-- Step 1: Enable `vector` extension + create `threads` table + user/created_at B-Tree index
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE threads (
    id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    -- FIX: Removed `UNIQUE` from user_id. One user must be allowed to create MANY threads.
    user_id     TEXT NOT NULL,
    title       TEXT NOT NULL,
    -- FIX: `TIMESTAMPZ` -> `TIMESTAMPTZ` (missing 'T' in Timestamp with Time Zone).
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_thread_user_created_at ON threads (user_id, created_at DESC);


-- Step 2: Create `messages` table with foreign key to `threads`, role CHECK constraint, and (thread_id, created_at) index
-- FIX: Renamed `message` -> `messages` (plural, matching spec & consistent with `threads`).
CREATE TABLE messages (
    -- FIX: Cannot mix `UUID` + `BIGSERIAL` + `DEFAULT gen_random_uuid()`. Pick ONE: BIGSERIAL for auto-incrementing integer IDs.
    id          BIGSERIAL PRIMARY KEY,
    -- FIX: `REFERENCES thread(id)` -> `REFERENCES threads(id)` (must match exact table name from Step 1).
    thread_id   UUID NOT NULL REFERENCES threads(id) ON DELETE CASCADE,
    -- FIX: `CHECK` requires a boolean condition: added `role IN (...)`.
    role        TEXT NOT NULL CHECK (role IN ('user', 'assistant', 'system', 'tool')),
    content     TEXT NOT NULL,
    token_count INTEGER NOT NULL DEFAULT 0 CHECK (token_count >= 0),
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- FIX: Added missing semicolon `;` and matched table name `messages`.
CREATE INDEX idx_messages_thread_created ON messages (thread_id, created_at ASC);


-- Step 3: Create `document_chunks` table with JSONB metadata, VECTOR(1536), HNSW cosine index, and GIN metadata index
CREATE TABLE document_chunks (
    -- FIX: Removed `UUID` + `DEFAULT gen_random_uuid()` conflict; use `BIGSERIAL PRIMARY KEY`.
    id          BIGSERIAL PRIMARY KEY,
    doc_name    TEXT NOT NULL,
    -- FIX: Typo `CHECK (chunk)_index>=0)` -> `CHECK (chunk_index >= 0)`.
    chunk_index INTEGER NOT NULL CHECK (chunk_index >= 0),
    content     TEXT NOT NULL,
    metadata    JSONB NOT NULL DEFAULT '{}'::jsonb,
    embedding   VECTOR(1536) NOT NULL
);

-- FIX: pgvector HNSW index MUST specify an operator class (`vector_cosine_ops`) to match the `<=>` cosine operator.
CREATE INDEX idx_document_chunks_embedding ON document_chunks USING hnsw (embedding vector_cosine_ops);
CREATE INDEX idx_document_chunks_metadata ON document_chunks USING gin (metadata);


-- Step 4: Write a SELECT query retrieving top 5 cosine-similar chunks filtered by metadata->>'department' = 'engineering'
-- FIX 1: `id.chunk_index` -> `id, chunk_index, content,` (comma separates columns; dot means table.column).
-- FIX 2: Moved `WHERE` BEFORE `ORDER BY` (SQL clause order is SELECT -> FROM -> WHERE -> ORDER BY -> LIMIT).
-- FIX 3: Added `LIMIT 5;` to return only the top 5 results.
SELECT
    id,
    chunk_index,
    content,
    1 - (embedding <=> $1::vector) AS similarity
FROM document_chunks
WHERE metadata->>'department' = 'engineering'
ORDER BY embedding <=> $1::vector
LIMIT 5;
