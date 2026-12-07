"""
Lesson 3: RESTful APIs & FastAPI Architecture
Assignment Guide: 00-foundations/03_fastapi_service.md

Test in-process:
    python 00-foundations/03_fastapi_service.py
Or run live server:
    uvicorn 00-foundations.03_fastapi_service:app --reload
"""

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field


# TODO Conceptual Comment (Step 4):
# 1. Why does FastAPI return 422 automatically when invalid data (e.g., temperature=5.0) is sent?
# 2. Why inject `store = Depends(get_store)` instead of using `_PROMPT_STORE` directly inside routes?


# TODO Step 1: Define `PromptCreate` and `PromptResponse` Pydantic models


# TODO Step 2: Initialize `app = FastAPI(...)`, `_PROMPT_STORE`, and `get_store()` dependency


# TODO Step 3: Implement routes:
# - GET  /health
# - POST /prompts (returns 201)
# - GET  /prompts (returns list[PromptResponse])
# - GET  /prompts/{prompt_id} (returns 404 if missing)


# TODO Step 4: Write `TestClient(app)` assertions for 200, 201, 422, 404, and list endpoint
if __name__ == "__main__":
    print("Start with Step 1 in 00-foundations/03_fastapi_service.md!")
