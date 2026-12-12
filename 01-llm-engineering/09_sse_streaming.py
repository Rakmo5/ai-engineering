"""
Lesson 9: Streaming Responses & SSE (Server-Sent Events)
Assignment Guide: 01-llm-engineering/09_sse_streaming.md

Run:
    python 01-llm-engineering/09_sse_streaming.py
"""

import asyncio
import json
from collections.abc import AsyncGenerator
from typing import Optional
from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field


# TODO Conceptual Comment (Step 4):
# 1. Why must every SSE frame end with `\n\n` instead of a single `\n`?
# 2. Why add `"X-Accel-Buffering": "no"` header when running FastAPI behind Nginx?


# TODO Step 1: Define `StreamChatRequest` (prompt, optional stop_word) and `app = FastAPI(...)`


# TODO Step 2: Implement `async def token_stream_generator(...) -> AsyncGenerator[str, None]`
# - Check `await request.is_disconnected()`
# - Stop early if `stop_word` matches
# - Yield `f"data: {json_payload}\n\n"` and end with `"data: [DONE]\n\n"`


# TODO Step 3: Implement `POST /chat/stream` returning `StreamingResponse(..., media_type="text/event-stream")`


# TODO Step 4: Manually type the `if __name__ == "__main__":` test driver from `09_sse_streaming.md`
