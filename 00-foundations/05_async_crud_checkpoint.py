"""
Lesson 5: Phase 0 Checkpoint — Integrated Async REST + SQLAlchemy CRUD
Assignment Guide: 00-foundations/05_async_crud_checkpoint.md

Run tests:
    python -m pytest 00-foundations/05_async_crud_checkpoint.py -v
"""

from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.testclient import TestClient
from pydantic import BaseModel, ConfigDict, Field
# FIX 1: Removed unused `from requests import session` (dead autocomplete import).
from sqlalchemy import Integer, String, select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


# Conceptual Comments (Step 4):
# 1. Why call `await db.refresh(row)` after `await db.commit()`?
#    In async SQLAlchemy, implicit lazy loading is forbidden. After commit, `refresh(row)`
#    explicitly re-selects the row in an async-safe way to populate DB-generated defaults (like `id`).
# 2. Why wrap `TestClient(app)` inside a `with` statement when testing?
#    `with TestClient(app)` runs FastAPI's `lifespan` startup/shutdown events; without `with`,
#    `Base.metadata.create_all` never runs and the database tables are never created.


# Step 1: Database engine, AsyncSessionLocal, Base, and PromptRunRow
# FIX 2: Typo `prompt_rub.db` -> `prompt_runs.db`.
DATABASE_URL = "sqlite+aiosqlite:///./prompt_runs.db"
engine = create_async_engine(DATABASE_URL, echo=False)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


class PromptRunRow(Base):
    __tablename__ = "prompt_runs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    model_name: Mapped[str] = mapped_column(String(80), nullable=False)
    prompt_text: Mapped[str] = mapped_column(String(500), nullable=False)
    tokens_used: Mapped[int] = mapped_column(Integer, nullable=False)


# Step 2: Pydantic Contracts & get_db() Dependency
class PromptRunCreate(BaseModel):
    model_name: str = Field(..., min_length=2)
    prompt_text: str = Field(..., min_length=1)
    tokens_used: int = Field(..., gt=0)


class PromptRunOut(PromptRunCreate):
    id: int = Field(...)
    model_config = ConfigDict(from_attributes=True)


# FIX 3 (Type clarity): Async generator dependency yields AsyncSession.
async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        yield session


# Step 3: Lifespan + 4 Async Endpoints
# FIX 4: `FastApi` -> `FastAPI` (Python is case-sensitive; `FastApi` raises NameError).
@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()


app = FastAPI(title="Prompt Run Service", lifespan=lifespan)


@app.post("/runs", response_model=PromptRunOut, status_code=status.HTTP_201_CREATED)
async def create_run(
    payload: PromptRunCreate,
    db: AsyncSession = Depends(get_db),
) -> PromptRunRow:
    # FIX 5: Replaced `PromptRunRow(title=payload.title)` (from Notes example)
    # with `**payload.model_dump()` matching `model_name`, `prompt_text`, `tokens_used`.
    row = PromptRunRow(**payload.model_dump())
    db.add(row)
    await db.commit()
    await db.refresh(row)
    return row


# FIX 6: Added missing `GET /runs` endpoint to list all runs.
@app.get("/runs", response_model=list[PromptRunOut])
async def list_runs(db: AsyncSession = Depends(get_db)) -> list[PromptRunRow]:
    result = await db.execute(select(PromptRunRow))
    return list(result.scalars().all())


@app.get("/runs/{run_id}", response_model=PromptRunOut)
async def get_run(
    run_id: int,
    db: AsyncSession = Depends(get_db),
) -> PromptRunRow:
    result = await db.execute(select(PromptRunRow).where(PromptRunRow.id == run_id))
    row = result.scalar_one_or_none()
    if row is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Run {run_id} not in database",
        )
    return row


# FIX 7: Added missing `DELETE /runs/{run_id}` endpoint returning 204 or 404.
@app.delete("/runs/{run_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_run(
    run_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    result = await db.execute(select(PromptRunRow).where(PromptRunRow.id == run_id))
    row = result.scalar_one_or_none()
    if row is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Run {run_id} not in database",
        )
    await db.delete(row)
    await db.commit()


# Step 4: Pytest Automated Test Suite
def test_create_and_read_run() -> None:
    with TestClient(app) as client:
        res = client.post(
            "/runs",
            json={
                "model_name": "claude-3-5-sonnet",
                "prompt_text": "Summarize hybrid search.",
                "tokens_used": 140,
            },
        )
        assert res.status_code == 201
        created = res.json()
        run_id = created["id"]
        assert created["model_name"] == "claude-3-5-sonnet"

        get_res = client.get(f"/runs/{run_id}")
        assert get_res.status_code == 200
        assert get_res.json()["tokens_used"] == 140

        list_res = client.get("/runs")
        assert list_res.status_code == 200
        assert len(list_res.json()) >= 1


def test_invalid_tokens_returns_422() -> None:
    with TestClient(app) as client:
        res = client.post(
            "/runs",
            json={
                "model_name": "gpt-4o-mini",
                "prompt_text": "Test negative tokens",
                "tokens_used": -5,
            },
        )
        assert res.status_code == 422


def test_delete_and_404() -> None:
    with TestClient(app) as client:
        create_res = client.post(
            "/runs",
            json={
                "model_name": "llama-3.1-8b",
                "prompt_text": "Temporary run",
                "tokens_used": 50,
            },
        )
        assert create_res.status_code == 201
        run_id = create_res.json()["id"]

        del_res = client.delete(f"/runs/{run_id}")
        assert del_res.status_code == 204

        missing_res = client.get(f"/runs/{run_id}")
        assert missing_res.status_code == 404
