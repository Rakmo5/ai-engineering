# Assignment 05: Phase 0 Checkpoint — Integrated Async REST + SQLAlchemy CRUD

* **Target file to edit:** `00-foundations/05_async_crud_checkpoint.py`
* **Video to watch:** [Async SQLAlchemy - Async Database Engines, Sessions and FastAPI Dependencies](https://www.youtube.com/watch?v=T0JXFhJ7pM0)
* **Run & test command:** `pytest 00-foundations/05_async_crud_checkpoint.py -v` *(also runnable via `python 00-foundations/05_async_crud_checkpoint.py`)*
* **Goal:** Combine Lessons 1–4 into one real microservice: **FastAPI + Pydantic v2 + Async SQLAlchemy (`aiosqlite`) + `Depends(get_db)` + automated `pytest` tests**.
  *(Zero Docker/Postgres setup needed right now—`sqlite+aiosqlite` runs in-process with identical async SQLAlchemy 2.0 code!)*

---

## 1. Quick Syntax Reference (Read First!)

### Worked Example (Different Domain: `Notes` Microservice)
Read how the 4 layers connect cleanly:

```python
from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field
from sqlalchemy import Integer, String, select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

# 1. Database Engine & Session Factory (async!)
DATABASE_URL = "sqlite+aiosqlite:///./notes_demo.db"
engine = create_async_engine(DATABASE_URL, echo=False)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)

class Base(DeclarativeBase):
    pass

# 2. SQLAlchemy ORM Table
class NoteRow(Base):
    __tablename__ = "notes"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(120), nullable=False)

# 3. Pydantic Contracts
class NoteCreate(BaseModel):
    title: str = Field(..., min_length=1)

class NoteOut(NoteCreate):
    id: int
    model_config = {"from_attributes": True}  # Allows reading from ORM objects!

# 4. Dependency Provider
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session

# 5. Lifespan creates tables once on startup
@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(lifespan=lifespan)

@app.post("/notes", response_model=NoteOut, status_code=201)
async def create_note(payload: NoteCreate, db: AsyncSession = Depends(get_db)):
    row = NoteRow(title=payload.title)
    db.add(row)
    await db.commit()
    await db.refresh(row)
    return row

@app.get("/notes/{note_id}", response_model=NoteOut)
async def get_note(note_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(NoteRow).where(NoteRow.id == note_id))
    row = result.scalar_one_or_none()
    if row is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return row
```

> **Key Detail:** Notice `with TestClient(app) as client:` (using a `with` block!) triggers FastAPI's `lifespan` startup so tables actually get created before tests run.

---

## 2. Your Step-by-Step Milestones

Open `00-foundations/05_async_crud_checkpoint.py` and build an **AI Prompt Run Log API** (`prompt_runs` table):

### Step 1: Engine, Session & `PromptRunRow` ORM Model
* Use `DATABASE_URL = "sqlite+aiosqlite:///./prompt_runs.db"`.
* Create `engine`, `AsyncSessionLocal`, and `Base(DeclarativeBase)`.
* Create `PromptRunRow(Base)` (`__tablename__ = "prompt_runs"`) with columns:
  * `id`: `Mapped[int]` (`primary_key=True, autoincrement=True`)
  * `model_name`: `Mapped[str]` (`String(80), nullable=False`)
  * `prompt_text`: `Mapped[str]` (`String(500), nullable=False`)
  * `tokens_used`: `Mapped[int]` (`Integer, nullable=False`)

### Step 2: Pydantic Contracts & `get_db()` Dependency
* `PromptRunCreate(BaseModel)`: `model_name` (`min_length=2`), `prompt_text` (`min_length=1`), `tokens_used` (`gt=0`).
* `PromptRunOut(PromptRunCreate)`: `id: int`, with `model_config = ConfigDict(from_attributes=True)`.
* `async def get_db()` yielding an `AsyncSession`.

### Step 3: Lifespan + 4 Async Endpoints
* Wire `lifespan` to run `Base.metadata.create_all` on startup.
* Implement:
  1. `POST /runs` (`201`) — inserts a `PromptRunRow`, commits, refreshes, returns it.
  2. `GET /runs` (`200`) — returns `list[PromptRunOut]` via `select(PromptRunRow)`.
  3. `GET /runs/{run_id}` (`200` / `404`) — returns row or `404` if missing.
  4. `DELETE /runs/{run_id}` (`204` / `404`) — deletes row and commits, or raises `404` if missing.

### Step 4: Pytest Test Functions + Conceptual Comment
* Write 3 `def test_*()` functions in the same file (using `with TestClient(app) as client:`):
  1. `test_create_and_read_run()`: `POST /runs` $\to$ `201`, then `GET /runs/{id}` $\to$ `200` matches data.
  2. `test_invalid_tokens_returns_422()`: `POST /runs` with `tokens_used: -5` $\to$ `422`.
  3. `test_delete_and_404()`: `DELETE /runs/{id}` $\to$ `204`, then `GET /runs/{id}` $\to$ `404`.
* Run `pytest 00-foundations/05_async_crud_checkpoint.py -v` and make sure all 3 tests pass!
* Add a 2-line comment at top: *Why do we call `await db.refresh(row)` after `await db.commit()`, and why does `TestClient` need `with TestClient(app) as client:`?*
