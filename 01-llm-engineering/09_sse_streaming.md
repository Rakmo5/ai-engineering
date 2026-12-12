# Assignment 09: Streaming Responses & SSE (Opening the Black Box)

* **Target file to edit:** `01-llm-engineering/09_sse_streaming.py`
* **Video to watch:** [FastAPI Server-Sent Events (SSE): Stream Data to Clients in Real Time](https://www.youtube.com/watch?v=pnK1O_FCM9w)
* **Official Docs:** [FastAPI StreamingResponse](https://fastapi.tiangolo.com/advanced/custom-response/#streamingresponse)
* **Run tests:** `python 01-llm-engineering/09_sse_streaming.py`
* **Goal:** Build a raw FastAPI SSE endpoint **from scratch** (no wrapper hiding the wire protocol) that streams simulated LLM tokens over `text/event-stream`, handles stop-sequences, and stops generating immediately if `await request.is_disconnected()` is `True`.

---

## 1. Opening the Black Box: What Actually Travels Over the Wire

When an LLM API streams tokens, there is **no magic**—it is just a normal HTTP response kept open, where the server yields UTF-8 text lines following the **SSE wire format**:

```text
HTTP/1.1 200 OK
Content-Type: text/event-stream
Cache-Control: no-cache

data: {"token": "Hello", "index": 0}\n\n
data: {"token": " world", "index": 1}\n\n
data: [DONE]\n\n
```

Three critical rules of SSE:
1. **Media Type:** Must be `media_type="text/event-stream"`.
2. **Exact Frame Delimiter:** Every event **must** start with `data: ` and end with **two newlines `\n\n`** (one `\n` is not enough—browsers/clients buffer until `\n\n`!).
3. **Disconnect Guard (`request.is_disconnected()`):** If a user hits "Stop" or closes their browser tab mid-stream, an unguarded generator keeps calling the LLM and burning your API budget. Checking `if await request.is_disconnected(): break` cuts off generation immediately.

---

## 2. Worked Example (Different Domain: `Live Build Logs`)

```python
import asyncio
import json
from collections.abc import AsyncGenerator
from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse

app = FastAPI()

async def log_event_generator(request: Request) -> AsyncGenerator[str, None]:
    steps = ["Pulling repo", "Building image", "Running tests", "Deployed"]
    for idx, step in enumerate(steps):
        if await request.is_disconnected():
            break  # Stop work immediately if client disconnected!
        payload = json.dumps({"step": idx, "message": step})
        yield f"data: {payload}\n\n"  # <-- Note the `data: ` prefix and `\n\n`!
        await asyncio.sleep(0.05)
    yield "data: [DONE]\n\n"

@app.get("/build-logs")
async def stream_build_logs(request: Request) -> StreamingResponse:
    return StreamingResponse(
        log_event_generator(request),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )
```

> Why `"X-Accel-Buffering": "no"`? It tells **Nginx** (remember System Design #7!) NOT to buffer the stream—flush every token straight to the user immediately!

---

## 3. Your Step-by-Step Milestones

Open `01-llm-engineering/09_sse_streaming.py` and build:

### Step 1: Request Schema (`StreamChatRequest`)
* `prompt: str = Field(..., min_length=1)`
* `stop_word: Optional[str] = None` (e.g. `"STOP"`)

### Step 2: Async Token Generator (`token_stream_generator`)
Write `async def token_stream_generator(request: Request, prompt: str, stop_word: Optional[str] = None) -> AsyncGenerator[str, None]:`
* Split a simulated LLM response into word tokens (e.g., `"FastAPI streams SSE frames directly over HTTP without buffering each token".split()`).
* Loop with `enumerate(...)`:
  1. Check `if await request.is_disconnected(): break`.
  2. If `stop_word` is provided and `token == stop_word`, break **before** yielding that stop token!
  3. Format JSON `{"index": idx, "token": token}` and `yield f"data: {payload}\n\n"`.
  4. `await asyncio.sleep(0.03)` to simulate token latency.
* Yield `"data: [DONE]\n\n"` at the end.

### Step 3: FastAPI Route (`POST /chat/stream`)
* Accept `payload: StreamChatRequest` and `request: Request`.
* Return `StreamingResponse(token_stream_generator(...), media_type="text/event-stream", headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})`.

### Step 4: Reference `if __name__ == "__main__":` Driver (Type Manually Into Your File!)
Type this test harness yourself at the bottom of `01-llm-engineering/09_sse_streaming.py`:

```python
if __name__ == "__main__":
    client = TestClient(app)

    # Test 1: Normal stream inspects raw SSE frames and [DONE] terminator
    with client.stream("POST", "/chat/stream", json={"prompt": "Explain SSE"}) as resp:
        assert resp.status_code == 200
        assert "text/event-stream" in resp.headers["content-type"]
        lines = [line for line in resp.iter_lines() if line]
        print("Raw SSE lines received:", len(lines))
        for line in lines[:4]:
            print(" ", line)
        assert lines[-1] == "data: [DONE]"

    # Test 2: Stop-word halts stream early
    with client.stream(
        "POST", "/chat/stream", json={"prompt": "Explain SSE", "stop_word": "over"}
    ) as resp:
        assert resp.status_code == 200
        lines = [line for line in resp.iter_lines() if line]
        joined = " ".join(lines)
        assert "buffering" not in joined
        print("Stop-word halted stream cleanly! Total lines:", len(lines))
```

### Conceptual Comment (2 Lines at Top of File)
1. Why must every SSE frame end with `\n\n` instead of a single `\n`?
2. Why add `"X-Accel-Buffering": "no"` when running behind Nginx?
