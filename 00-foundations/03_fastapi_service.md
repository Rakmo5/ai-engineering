# Assignment 03: RESTful APIs & FastAPI Architecture (Code-Along Guide)

* **Target file to edit:** `00-foundations/03_fastapi_service.py`
* **Video to watch:** [Python API Development - Comprehensive Course for Beginners](https://www.youtube.com/watch?v=0sOvCWFmrtA) *(Watch the FastAPI setup, Pydantic schemas, path/query params, and dependency injection sections — first ~1.5 hrs at 1.5x)*
* **Official Docs:** [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)
* **Run server command:** `uvicorn 00-foundations.03_fastapi_service:app --reload`
* **Test command (without leaving server running):** `python 00-foundations/03_fastapi_service.py`
* **Goal:** Build a production-style FastAPI microservice (`Task / Prompt Registry API`) with Pydantic request/response contracts, dependency injection (`Depends`), proper HTTP status codes (`201`, `404`), and automated `TestClient` checks.

---

## 1. Quick Syntax Reference (Read First!)

### Worked Example (Different Domain: `BookService`)
Look at how FastAPI connects **Pydantic models** (Lesson 1) + **HTTP status codes** + **Dependency Injection (`Depends`)**:

```python
from typing import Dict
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

app = FastAPI(title="Book Store API")

# 1. Request & Response Contracts
class BookCreate(BaseModel):
    title: str = Field(..., min_length=1)
    pages: int = Field(..., gt=0)

class BookResponse(BookCreate):
    id: int

# 2. Fake in-memory database + Dependency Provider
_BOOK_DB: Dict[int, BookResponse] = {}

def get_book_db() -> Dict[int, BookResponse]:
    return _BOOK_DB

# 3. Endpoints
@app.post("/books", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
async def create_book(
    payload: BookCreate,
    db: Dict[int, BookResponse] = Depends(get_book_db),
) -> BookResponse:
    new_id = len(db) + 1
    book = BookResponse(id=new_id, **payload.model_dump())
    db[new_id] = book
    return book

@app.get("/books/{book_id}", response_model=BookResponse)
async def get_book(
    book_id: int,
    db: Dict[int, BookResponse] = Depends(get_book_db),
) -> BookResponse:
    if book_id not in db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book {book_id} not found",
        )
    return db[book_id]

# 4. Automated TestClient (runs in-process without needing uvicorn!)
if __name__ == "__main__":
    client = TestClient(app)
    res = client.post("/books", json={"title": "Clean Code", "pages": 464})
    assert res.status_code == 201
    print("Created:", res.json())
```

### Why `Depends(...)` Matters in AI Systems
Later in this course, your routes won't talk to an in-memory dict—they will inject a **PostgreSQL async session**, an **OpenAI/Bedrock client**, or a **current authenticated user**. Using `Depends(...)` now lets you swap the real DB for a mock DB during testing cleanly.

---

## 2. Your Step-by-Step Milestones

Open `00-foundations/03_fastapi_service.py` and build **one step at a time**:

### Step 1: Define Your Pydantic Schemas
* `PromptCreate(BaseModel)`:
  * `name: str` (`min_length=2`)
  * `template: str` (`min_length=5`)
  * `temperature: float = Field(0.2, ge=0.0, le=2.0)`
* `PromptResponse(PromptCreate)`:
  * `id: int`

### Step 2: Set Up `app`, Store, and `Depends` Provider
* Create `app = FastAPI(title="AI Prompt Registry API")`.
* Create an in-memory store `_PROMPT_STORE: dict[int, PromptResponse] = {}`.
* Write `def get_store() -> dict[int, PromptResponse]:` returning `_PROMPT_STORE`.

### Step 3: Implement 3 Endpoints
1. `GET /health` $\to$ returns `{"status": "ok"}` (`200 OK`).
2. `POST /prompts` (`status_code=status.HTTP_201_CREATED`, `response_model=PromptResponse`):
   * Accepts `payload: PromptCreate` and `store = Depends(get_store)`.
   * Assigns `new_id = len(store) + 1`, saves `PromptResponse`, returns it.
3. `GET /prompts/{prompt_id}` (`response_model=PromptResponse`):
   * Looks up `prompt_id` in `store`.
   * If missing, raises `HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=...)`.
   * Also add `GET /prompts` returning `list[PromptResponse]` (all stored prompts).

### Step 4: Write `TestClient` Self-Tests + Conceptual Comment
Inside `if __name__ == "__main__":`, use `TestClient(app)` to test and `assert`:
1. `GET /health` returns `200`.
2. `POST /prompts` with valid JSON returns `201` and an `id`.
3. `POST /prompts` with invalid `temperature: 5.0` returns `422` (Pydantic validation failure!).
4. `GET /prompts/999` returns `404`.
5. `GET /prompts` returns a list of length 1.

At the top of the file, answer in 2 lines:
* *Why does FastAPI return `422 Unprocessable Entity` automatically when `temperature=5.0` is sent?*
* *Why use `Depends(get_store)` instead of accessing `_PROMPT_STORE` directly as a global variable inside every route?*
