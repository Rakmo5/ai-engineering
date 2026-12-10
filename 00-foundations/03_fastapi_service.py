"""
Lesson 3: RESTful APIs & FastAPI Architecture
Assignment Guide: 00-foundations/03_fastapi_service.md

Test in-process:
    python 00-foundations/03_fastapi_service.py
Or run live server:
    uvicorn 00-foundations.03_fastapi_service:app --reload
"""

from typing import Dict

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field


# Conceptual Answers (Step 4):
# 1. Why does FastAPI return 422 automatically when invalid data (e.g., temperature=5.0) is sent?
#    FastAPI automatically validates incoming JSON against the Pydantic `PromptCreate` schema
#    before calling the route function; if validation fails, it returns 422 Unprocessable Entity.
# 2. Why inject `store = Depends(get_prompt_db)` instead of using `_PROMPT_STORE` directly inside routes?
#    Dependency injection decouples routes from storage so we can swap in PostgreSQL or a mock DB
#    during testing without rewriting endpoint logic.


# Step 1: Define `PromptCreate` and `PromptResponse` Pydantic models
class PromptCreate(BaseModel):
    text: str = Field(..., min_length=1, examples=["What is the capital of France?"])
    temperature: float = Field(0.2, ge=0.0, le=2.0)


class PromptResponse(PromptCreate):
    id: str = Field(..., examples=["1"])


# Step 2: Initialize `app = FastAPI(...)`, `_PROMPT_STORE`, and `get_prompt_db()` dependency
app = FastAPI(title="Prompt Service")

_PROMPT_STORE: Dict[str, PromptResponse] = {}


def get_prompt_db() -> Dict[str, PromptResponse]:
    return _PROMPT_STORE


# Step 3: Implement routes
@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/prompts", response_model=PromptResponse, status_code=status.HTTP_201_CREATED)
async def create_prompt(
    payload: PromptCreate,
    db: Dict[str, PromptResponse] = Depends(get_prompt_db),
) -> PromptResponse:
    new_id = str(len(db) + 1)
    record = PromptResponse(id=new_id, **payload.model_dump())
    db[new_id] = record
    return record


@app.get("/prompts", response_model=list[PromptResponse])
async def list_prompts(
    store: Dict[str, PromptResponse] = Depends(get_prompt_db),
) -> list[PromptResponse]:
    return list(store.values())


@app.get("/prompts/{prompt_id}", response_model=PromptResponse)
async def get_prompt(
    prompt_id: str,
    db: Dict[str, PromptResponse] = Depends(get_prompt_db),
) -> PromptResponse:
    if prompt_id not in db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Prompt {prompt_id} not found",
        )
    return db[prompt_id]


# Step 4: `TestClient(app)` assertions for 200, 201, 422, 404, and list endpoint
if __name__ == "__main__":
    _PROMPT_STORE.clear()
    client = TestClient(app)

    # 1. GET /health -> 200
    res_health = client.get("/health")
    assert res_health.status_code == 200
    assert res_health.json() == {"status": "ok"}

    # 2. POST /prompts -> 201
    res_create = client.post(
        "/prompts",
        json={"text": "Capital of India is New Delhi", "temperature": 0.3},
    )
    assert res_create.status_code == 201
    created = res_create.json()
    assert created["id"] == "1"
    print("Created (201):", created)

    # 3. POST /prompts with invalid temperature -> 422
    res_invalid = client.post(
        "/prompts",
        json={"text": "Bad temperature", "temperature": 5.0},
    )
    assert res_invalid.status_code == 422
    print("Rejected invalid temperature (422)")

    # 4. GET /prompts -> 200 with 1 item
    res_list = client.get("/prompts")
    assert res_list.status_code == 200
    assert len(res_list.json()) == 1

    # 5. GET /prompts/999 -> 404
    res_missing = client.get("/prompts/999")
    assert res_missing.status_code == 404
    print("Missing ID handled (404)")

    print("ALL FASTAPI TESTS PASSED!")
