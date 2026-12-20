"""
Lesson 11: Phase 1 Capstone — Enterprise Extraction & Streaming Microservice
Assignment Guide: 01-llm-engineering/11_phase1_capstone.md

Run tests:
    python -m pytest 01-llm-engineering/11_phase1_capstone.py -v
"""

import asyncio
import json
import time
from collections.abc import AsyncGenerator
import tiktoken
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import StreamingResponse
from fastapi.testclient import TestClient
from pydantic import BaseModel, ConfigDict, Field, ValidationError, model_validator


# Step 1: Contracts (`InvoiceExtraction`, `ExtractRequest`, `ExtractResponse`)
class InvoiceExtraction(BaseModel):
    # FIX 1: Must assign `model_config = ConfigDict(...)` (bare `ConfigDict(...)` does nothing).
    model_config = ConfigDict(extra="forbid")

    vendor_name: str = Field(min_length=1)
    invoice_number: str = Field(min_length=1)
    subtotal: float = Field(ge=0.0)
    tax: float = Field(ge=0.0)
    total: float = Field(ge=0.0)

    @model_validator(mode="after")
    def final_total_check(self) -> "InvoiceExtraction":
        # FIX 2: Added missing `:` at end of `if`, and changed `>= 0.01` -> `> 0.01`.
        if abs((self.subtotal + self.tax) - self.total) > 0.01:
            raise ValueError("subtotal + tax must equal total")
        return self


class ExtractRequest(BaseModel):
    raw_text: str = Field(min_length=5)
    max_input_tokens: int = Field(2000, gt=0)


class ExtractResponse(BaseModel):
    invoice: InvoiceExtraction
    model_used: str
    input_tokens: int
    cost_usd: float
    latency_ms: float
    attempts: int


# Step 2: Token Guard + Simulated Resilient Extraction Engine
def count_tokens(text: str, encoding_name: str = "o200k_base") -> int:
    encoding = tiktoken.get_encoding(encoding_name)
    return len(encoding.encode(text))


def extract_with_resilience(raw_text: str) -> tuple[InvoiceExtraction, str, float, int]:
    # FIX 3: Removed duplicate `raw_text: str` parameter in signature.
    def simulated_llm_json(model_name: str, text: str, attempt: int) -> str:
        # FIX 4: Fixed typo `startwith` -> `startswith`.
        if "SIMULATE_OUTAGE" in text and model_name.startswith("bedrock/"):
            raise RuntimeError("Bedrock 503 outage")
        if "SIMULATE_BAD_MATH" in text and attempt == 1:
            return '{"vendor_name":"Acme Corp","invoice_number":"INV-102","subtotal":100.00,"tax":18.0,"total":999.0}'
        return '{"vendor_name": "Acme Corp", "invoice_number": "INV-101", "subtotal": 100.0, "tax": 18.0, "total": 118.0}'

    models = ["bedrock/anthropic.claude-3-5-sonnet-20240620-v1:0", "gpt-4o-mini"]
    attempts = 0

    for model_name in models:
        for attempt in (1, 2):
            # FIX 5: `attempts =+ 1` assigns +1 (always 1); `attempts += 1` actually increments!
            attempts += 1
            try:
                raw_json = simulated_llm_json(model_name, raw_text, attempt)
                invoice = InvoiceExtraction.model_validate_json(raw_json)
                cost_usd = 0.0012 if model_name.startswith("bedrock/") else 0.0001
                return invoice, model_name, cost_usd, attempts
            except ValidationError:
                continue
            except RuntimeError:
                break

    # FIX 6: Unindented OUTSIDE `for model_name in models:` so fallback model runs first,
    #        and fixed typo `details=` -> `detail=`.
    raise HTTPException(status_code=502, detail="All models failed")


# Step 3: FastAPI App, Metrics, Extraction & SSE Endpoints
app = FastAPI(title="Enterprise Extraction Microservice")

metrics = {"total_requests": 0, "total_cost_usd": 0.0}


# FIX 7: `response_model=ExtractResponse` belongs on `@app.post(...)`, NOT as an argument to `extract()`,
#        and `extract` must accept `payload: ExtractRequest`.
@app.post("/extract", response_model=ExtractResponse)
async def extract(payload: ExtractRequest) -> ExtractResponse:
    input_tokens = count_tokens(payload.raw_text)
    if input_tokens > payload.max_input_tokens:
        raise HTTPException(status_code=413, detail="Token budget exceeded")

    # FIX 8: Fixed `time.pref_counter()` / `time.pred_counter()` -> `time.perf_counter()`.
    start = time.perf_counter()
    # FIX 9: Unpack the 4 values returned by `extract_with_resilience`.
    invoice, model_used, cost_usd, attempts = extract_with_resilience(payload.raw_text)
    latency_ms = round((time.perf_counter() - start) * 1000, 2)

    metrics["total_requests"] += 1
    metrics["total_cost_usd"] += cost_usd

    # FIX 10: Pass keyword values (`field=value`), not type annotations (`field: Type`).
    return ExtractResponse(
        invoice=invoice,
        model_used=model_used,
        input_tokens=input_tokens,
        cost_usd=cost_usd,
        latency_ms=latency_ms,
        attempts=attempts,
    )


# FIX 11: Endpoint path `/metric` -> `/metrics` per spec.
@app.get("/metrics")
def get_metrics() -> dict:
    return metrics


# FIX 12: Implemented `extraction_stream_generator` and wired `ExtractRequest` (was referencing
#         `StreamChatRequest` and `token_stream_generator` from Lesson 9).
async def extraction_stream_generator(
    request: Request, raw_text: str
) -> AsyncGenerator[str, None]:
    steps = ["Checking token budget", "Calling model", "Validating schema", "Complete"]
    for idx, step in enumerate(steps):
        if await request.is_disconnected():
            break
        frame = json.dumps({"step": idx, "status": step, "chars": len(raw_text)})
        yield f"data: {frame}\n\n"
        await asyncio.sleep(0.02)
    yield "data: [DONE]\n\n"


@app.post("/extract/stream")
async def stream(payload: ExtractRequest, request: Request) -> StreamingResponse:
    return StreamingResponse(
        extraction_stream_generator(request=request, raw_text=payload.raw_text),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )


# Step 4: Automated Pytest Suite
def test_extract_valid_invoice() -> None:
    client = TestClient(app)
    res = client.post(
        "/extract",
        json={"raw_text": "Invoice #INV-101 from Acme Corp. Subtotal 100, Tax 18, Total 118."},
    )
    assert res.status_code == 200
    data = res.json()
    assert data["invoice"]["total"] == 118.0
    assert data["model_used"].startswith("bedrock/")


def test_token_budget_exceeded_returns_413() -> None:
    client = TestClient(app)
    huge_text = "invoice item line " * 500
    res = client.post("/extract", json={"raw_text": huge_text, "max_input_tokens": 50})
    assert res.status_code == 413


def test_self_healing_bad_math_and_fallback() -> None:
    client = TestClient(app)
    r1 = client.post("/extract", json={"raw_text": "SIMULATE_BAD_MATH Invoice #102"})
    assert r1.status_code == 200
    assert r1.json()["attempts"] == 2

    r2 = client.post("/extract", json={"raw_text": "SIMULATE_OUTAGE Invoice #103"})
    assert r2.status_code == 200
    assert r2.json()["model_used"] == "gpt-4o-mini"


def test_sse_stream_endpoint() -> None:
    client = TestClient(app)
    with client.stream("POST", "/extract/stream", json={"raw_text": "Invoice #104"}) as resp:
        assert resp.status_code == 200
        assert "text/event-stream" in resp.headers["content-type"]
        lines = [line for line in resp.iter_lines() if line]
        assert lines[-1] == "data: [DONE]"
