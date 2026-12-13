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
# \n is not enough ,browsers/clients buffer until \n\n
# 2. Why add `"X-Accel-Buffering": "no"` header when running FastAPI behind Nginx?
# It tells ngnix not to buffer the stream, flush every token straight to client immediately

# TODO Step 1: Define `StreamChatRequest` (prompt, optional stop_word) and `app = FastAPI(...)`
app = FastAPI()
class StreamChatRequest(BaseModel):
    prompt: str = Field(...,min_length=1)
    stop_word: Optional[str] = None
# TODO Step 2: Implement `async def token_stream_generator(...) -> AsyncGenerator[str, None]`
# - Check `await request.is_disconnected()`
# - Stop early if `stop_word` matches
# - Yield `f"data: {json_payload}\n\n"` and end with `"data: [DONE]\n\n"`
async def token_stream_generator(request:Request,prompt:str,stop_word:Optional[str]=None)->AsyncGenerator[str,None]:
    
    steps = f"Response to {prompt} :FastAPI streams SSE frames directly over HTTP without buffering each token".split()
    for idx,step in enumerate(steps):
        if await request.is_disconnected():
            break # Stop immediately if client disconnects
        if stop_word is not None and step ==  stop_word:
            break
        payload = json.dumps({"step":idx,"message":step})
        yield f"data:{payload}\n\n"
        await asyncio.sleep(0.05)
    yield "data:[Done]\n\n"
 # TODO Step 3: Implement `POST /chat/stream` returning `StreamingResponse(..., media_type="text/event-stream")`   
@app.post("/chat/stream")
async def stream(payload:StreamChatRequest,request:Request)->StreamingResponse:
    return StreamingResponse(
                            token_stream_generator(
                                request=request,
                                prompt=payload.prompt,
                                stop_word=payload.stop_word,
                                ),
                            # log_event_generator(request),
                            media_type="text/event-stream",
                            headers={"Cache-Control":"no-cache","X-Accel-Buffering":"no"},
                            )

# TODO Step 4: Manually type the `if __name__ == "__main__":` test driver from `09_sse_streaming.md`
if __name__ == "__main__":
    client = TestClient(app)
    
    # Test 1: Normal stream inspects raw SSE frames and [Done] terminator
    with client.stream("POST","/chat/stream",json={"prompt":"Explain SSE"}) as resp:
        assert resp.status_code == 200
        assert "text/event-stream" in resp.headers["content-type"]
        lines = [line  for line in resp.iter_lines() if line]
        print("Raw SSE lines received:",len(lines))
        for line in lines[:4]:
            print(" ",line)
        assert lines[-1] == "data:[Done]"
        
    # Test 2: Stop-word halts stream early
    with client.stream(
        "POST","/chat/stream",json={"prompt":"Explain SSE","stop_word":"over"}
    ) as resp:
        assert resp.status_code == 200
        lines = [line for line in resp.iter_lines() if line]
        joined = " ".join(lines)
        assert "buffering" not in joined
        print("Stop-word halted stream cleanly! Total lines:",len(lines))