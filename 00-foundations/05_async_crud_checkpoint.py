"""
Lesson 5: Phase 0 Checkpoint — Integrated Async REST + SQLAlchemy CRUD
Assignment Guide: 00-foundations/05_async_crud_checkpoint.md

Run tests:
    pytest 00-foundations/05_async_crud_checkpoint.py -v
"""

from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.testclient import TestClient
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import Integer, String, select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


# TODO Conceptual Comment (Step 4):
# 1. Why call `await db.refresh(row)` after `await db.commit()`?
# 2. Why wrap `TestClient(app)` inside a `with` statement when testing?


# TODO Step 1: Database engine (`sqlite+aiosqlite:///./prompt_runs.db`), AsyncSessionLocal, Base, and PromptRunRow


# TODO Step 2: Pydantic models (PromptRunCreate, PromptRunOut with from_attributes=True) and `async def get_db()`


# TODO Step 3: Lifespan (`create_all`) + FastAPI app + 4 endpoints:
# - POST /runs (201)
# - GET  /runs (200)
# - GET  /runs/{run_id} (200 or 404)
# - DELETE /runs/{run_id} (204 or 404)


# TODO Step 4: Write 3 pytest functions (`test_create_and_read_run`, `test_invalid_tokens_returns_422`, `test_delete_and_404`)
