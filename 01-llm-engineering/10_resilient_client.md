# Assignment 10: Provider Abstraction, AWS Bedrock & Resilient Retries

* **Target file to edit:** `01-llm-engineering/10_resilient_client.py`
* **Video to watch:** [AWS Bedrock Tutorial: How to Setup Amazon Bedrock in VSCode Python Programming](https://www.youtube.com/watch?v=TsLiW91GjPM)
* **Free AWS Skill Builder Course (Recommended for LinkedIn Badge):** [Amazon Bedrock Getting Started](https://explore.skillbuilder.aws/learn/course/external/view/elearning/17539/amazon-bedrock-getting-started)
* **Bonus Code Reference in Repo:** `01-llm-engineering/bedrock_integration.py` & `notes/amazon_bedrock_guide.md`
* **Run command:** `python 01-llm-engineering/10_resilient_client.py`
* **Goal:** Build a resilient **Multi-Provider LLM Router** (`ResilientLLMClient`) that retries transient `429 RateLimit` / AWS `ThrottlingException` errors using **bounded exponential backoff with jitter**, falls back from a primary model (e.g., `bedrock/anthropic.claude-3-5-sonnet-20240620-v1:0`) to a secondary model (e.g., `gpt-4o-mini`), and tracks total USD spend—without crashing on non-retryable `400 BadRequest` errors!

---

## 1. Core Concepts & Production Patterns (Read First!)

### A. AWS Bedrock `boto3` Converse API vs. `LiteLLM`
In real companies on AWS, you talk to Claude 3.5 Sonnet, Llama 3, or Amazon Titan through **Amazon Bedrock** (data stays inside your AWS VPC):
* **Native AWS SDK (`boto3`):** Uses `client = boto3.client("bedrock-runtime")` and `client.converse(modelId=..., messages=...)`. (Install later with `pip install boto3` when you have an AWS account.)
* **Unified Router (`LiteLLM` — already installed!):** Calls OpenAI, Anthropic, Gemini, Ollama, AND AWS Bedrock using **one identical function**:
  * `bedrock/anthropic.claude-3-5-sonnet-20240620-v1:0`
  * `gpt-4o-mini`
  * `ollama/llama3.1:8b`

### B. Bounded Exponential Backoff with Full Jitter
Why NEVER retry in a tight loop (`while True:`) or with a fixed `sleep(1)`?
* **Without bounds:** Infinite retries hang forever and drain budgets. Always cap `max_retries = 3`.
* **Without jitter:** If 500 workers hit a rate limit at `12:00:00`, and all 500 sleep *exactly* `2.0s`, they all wake up at `12:00:02` and crash the server again (**Thundering Herd**!).
* **Full Jitter Formula:**
  $$\text{sleep\_seconds} = \text{random.uniform}\Big(0,\; \min(\text{max\_delay},\; \text{base\_delay} \times 2^{\text{attempt}})\Big)$$

### C. Retryable vs. Non-Retryable Errors
* **Retryable (`TransientError`):** `429 Rate Limit`, AWS `ThrottlingException`, `502/503/504`, network timeout $\to$ **retry with backoff**.
* **Non-Retryable (`FatalClientError`):** `400 Bad Request`, `401 Unauthorized`, invalid schema $\to$ **fail fast immediately** (retrying won't fix a bad API key!).

---

## 2. Worked Example (Different Domain: `PaymentGatewayRetry`)

```python
import random
import time

class TransientGatewayError(Exception):
    pass

class InvalidCardError(Exception):
    pass

def backoff_with_jitter(attempt: int, base: float = 0.2, cap: float = 2.0) -> float:
    ceiling = min(cap, base * (2 ** attempt))
    return random.uniform(0.0, ceiling)

def charge_with_retry(fn, max_retries: int = 3):
    for attempt in range(max_retries + 1):
        try:
            return fn()
        except InvalidCardError:
            raise  # Never retry bad input!
        except TransientGatewayError:
            if attempt == max_retries:
                raise
            delay = backoff_with_jitter(attempt)
            time.sleep(delay)
```

---

## 3. Your Step-by-Step Milestones

Open `01-llm-engineering/10_resilient_client.py` and build **one step at a time**:

### Step 1: Errors, Data Contracts & Jitter Helper
* Define two custom exceptions: `RateLimitOrTransientError(Exception)` and `NonRetryableAuthOrBadRequestError(Exception)`.
* Define Pydantic model `LLMCallResult(BaseModel)`:
  * `model_used: str`
  * `content: str`
  * `input_tokens: int`
  * `output_tokens: int`
  * `cost_usd: float`
  * `attempts: int`
* Write `def compute_backoff_seconds(attempt: int, base_delay: float = 0.1, max_delay: float = 2.0) -> float` implementing the **Full Jitter** formula (`random.uniform(0, min(max_delay, base_delay * (2 ** attempt)))`).

### Step 2: Simulated Provider Adapter (`mock_provider_call`)
Write `def mock_provider_call(model_name: str, prompt: str, state: dict) -> dict:`
* Track call counts in `state` (e.g., `state["calls"] = state.get("calls", 0) + 1`).
* Simulate real failure scenarios based on `model_name` / `prompt`:
  1. If `prompt == "BAD_AUTH"`: raise `NonRetryableAuthOrBadRequestError("401 Invalid AWS IAM / API Key")`.
  2. If `model_name.startswith("bedrock/")` and `prompt == "BEDROCK_OUTAGE"`: always raise `RateLimitOrTransientError("AWS ThrottlingException")` so it forces fallback to `gpt-4o-mini`!
  3. If `model_name.startswith("bedrock/")` and `state["calls"] <= 2`: raise `RateLimitOrTransientError("429 Too Many Requests")` on the first 2 attempts, then succeed on attempt 3!
* On success return `{"content": f"[{model_name}] Answer to: {prompt}", "input_tokens": 120, "output_tokens": 80}`.

*(Bonus: If `os.getenv("RUN_LIVE_LITELLM") == "1"`, you can optionally route via `litellm.completion(...)`, while keeping `mock_provider_call` as the default deterministic test runner!)*

### Step 3: `ResilientLLMClient` with Fallback & Cost Tracking
Create `class ResilientLLMClient`:
* `__init__(self, primary_model: str, fallback_model: str, max_retries: int = 2)`:
  * Store pricing per 1M tokens (e.g., `bedrock/anthropic.claude-3-5-sonnet-20240620-v1:0`: `$3.00` in / `$15.00` out; `gpt-4o-mini`: `$0.15` in / `$0.60` out).
  * Track `self.total_cost_usd: float = 0.0`.
* Method `def complete(self, prompt: str) -> LLMCallResult`:
  * Try `[self.primary_model, self.fallback_model]` in order.
  * For each model, loop `attempt` from `0` to `self.max_retries`:
    * If `NonRetryableAuthOrBadRequestError` occurs: **re-raise immediately** (do NOT retry and do NOT fall back!).
    * If `RateLimitOrTransientError` occurs: if retries remain for this model, sleep `compute_backoff_seconds(attempt)` and retry; if retries exhausted on `primary_model`, break to `fallback_model`!
  * On success: calculate `cost_usd`, add to `self.total_cost_usd`, and return `LLMCallResult(...)`.
  * If all models fail, raise `RuntimeError("All providers exhausted")`.

### Step 4: Manually Type the `if __name__ == "__main__":` Test Driver

```python
if __name__ == "__main__":
    client = ResilientLLMClient(
        primary_model="bedrock/anthropic.claude-3-5-sonnet-20240620-v1:0",
        fallback_model="gpt-4o-mini",
        max_retries=2,
    )

    # Test 1: Primary succeeds after 2 transient 429 retries
    res1 = client.complete("Explain AWS Bedrock IAM roles")
    print("Test 1 OK:", res1.model_used, "| attempts:", res1.attempts, "| cost: $", res1.cost_usd)
    assert res1.model_used.startswith("bedrock/")
    assert res1.attempts == 3

    # Test 2: Primary has total outage -> automatically falls back to gpt-4o-mini
    res2 = client.complete("BEDROCK_OUTAGE")
    print("Test 2 Fallback OK:", res2.model_used, "| cost: $", res2.cost_usd)
    assert res2.model_used == "gpt-4o-mini"

    # Test 3: Non-retryable 401/400 fails fast without wasting retries or falling back
    try:
        client.complete("BAD_AUTH")
        raise AssertionError("Should have raised NonRetryableAuthOrBadRequestError")
    except NonRetryableAuthOrBadRequestError as err:
        print("Test 3 Fail-Fast OK:", err)

    print(f"Total Accumulated Spend: ${client.total_cost_usd:.6f}")
```

### Conceptual Comment (2 Lines at Top of File)
1. Why add **jitter** to exponential backoff when retrying `429 Rate Limit` or AWS `ThrottlingException`?
2. Why should `400 Bad Request` / `401 Unauthorized` **never** be retried or routed to a fallback model?
