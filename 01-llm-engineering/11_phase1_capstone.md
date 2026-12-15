# Assignment 11: Phase 1 Capstone — Enterprise Extraction & Streaming Microservice

* **Target file to edit:** `01-llm-engineering/11_phase1_capstone.py`
* **Run tests:** `python -m pytest 01-llm-engineering/11_phase1_capstone.py -v` *(and `python 01-llm-engineering/11_phase1_capstone.py`)*
* **Goal (Resume Project #1):** Combine everything from **Phase 0 + Phase 1** into a single production-ready FastAPI microservice:
  1. **Strict Pydantic Extraction Contract** (`InvoiceExtraction` with `@model_validator` checking subtotal + tax == total!).
  2. **Pre-flight Tokenomics Guard** (`tiktoken` check—rejects oversized invoices with `413 Payload Too Large` before burning API money!).
  3. **Resilient Fallback & Cost Logging** (primary Bedrock Claude $\to$ fallback `gpt-4o-mini` with bounded jitter retries & latency `perf_counter` tracking).
  4. **SSE Streaming Endpoint** (`POST /extract/stream` with `X-Accel-Buffering: no` and disconnect guard).

---

## 1. Architecture Blueprint

```text
POST /extract
   │
   ▼
[1. Token Budget Check (tiktoken)] --(> 10,000 tokens)--> 413 Payload Too Large
   │
   ▼
[2. Resilient LLM Call (Primary -> Retry w/ Jitter -> Fallback)]
   │
   ▼
[3. Pydantic InvoiceExtraction Validation + Self-Heal Retry on ValidationError]
   │
   ▼
200 OK: { "invoice": ..., "model_used": ..., "tokens": ..., "cost_usd": ..., "latency_ms": ... }
```

---

## 2. Your Step-by-Step Milestones

Open `01-llm-engineering/11_phase1_capstone.py` and build **one step at a time**:

### Step 1: Contracts (`InvoiceExtraction`, `ExtractRequest`, `ExtractResponse`)
* `InvoiceExtraction(BaseModel)` (`ConfigDict(extra="forbid")`):
  * `vendor_name: str` (`min_length=1`)
  * `invoice_number: str` (`min_length=1`)
  * `subtotal: float` (`ge=0.0`)
  * `tax: float` (`ge=0.0`)
  * `total: float` (`ge=0.0`)
  * `@model_validator(mode="after")`: verify `abs((self.subtotal + self.tax) - self.total) <= 0.01`, otherwise raise `ValueError("subtotal + tax must equal total")`.
* `ExtractRequest(BaseModel)`: `raw_text: str` (`min_length=5`), `max_input_tokens: int = Field(2000, gt=0)`.
* `ExtractResponse(BaseModel)`: `invoice: InvoiceExtraction`, `model_used: str`, `input_tokens: int`, `cost_usd: float`, `latency_ms: float`, `attempts: int`.

### Step 2: Token Guard + Simulated Resilient Extraction Engine
* Reuse `tiktoken.get_encoding("o200k_base")` to count `input_tokens` of `payload.raw_text`.
* If `input_tokens > payload.max_input_tokens`: raise `HTTPException(status_code=413, detail=...)`.
* Write `def extract_with_resilience(raw_text: str) -> tuple[InvoiceExtraction, str, float, int]:`
  * Simulate 2 provider behaviors deterministically:
    * If `"SIMULATE_BAD_MATH"` in `raw_text`: first LLM attempt returns invalid math (`subtotal: 100, tax: 18, total: 999`), fails `InvoiceExtraction.model_validate_json(...)`, then **self-heals on retry #2** with valid math (`total: 118`)!
    * If `"SIMULATE_OUTAGE"` in `raw_text`: primary (`bedrock/...`) raises `TransientError`, automatically falls back to `gpt-4o-mini`!
    * Otherwise returns valid JSON extraction on `bedrock/anthropic.claude-3-5-sonnet-20240620-v1:0`.

### Step 3: FastAPI Endpoints (`POST /extract` & `POST /extract/stream` + `GET /metrics`)
* `POST /extract` (`response_model=ExtractResponse`): runs token guard + `extract_with_resilience`, measures `latency_ms`, increments in-memory metrics (`total_requests`, `total_cost_usd`), returns `ExtractResponse`.
* `GET /metrics`: returns `{"total_requests": ..., "total_cost_usd": ...}`.
* `POST /extract/stream`: streams status steps (`Checking token budget`, `Calling model`, `Validating schema`, `Complete`) as SSE `data: ...\n\n` ending with `data: [DONE]\n\n` (with `request.is_disconnected()` check + `X-Accel-Buffering: no`).

### Step 4: Manually Type the `pytest` Test Suite From Below

```python
def test_extract_valid_invoice() -> None:
    client = TestClient(app)
    res = client.post("/extract", json={"raw_text": "Invoice #INV-101 from Acme Corp. Subtotal 100, Tax 18, Total 118."})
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
```
