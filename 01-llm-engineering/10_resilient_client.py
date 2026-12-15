"""
Lesson 10: Provider Abstraction, AWS Bedrock & Resilient Retries
Assignment Guide: 01-llm-engineering/10_resilient_client.md

Run:
    python 01-llm-engineering/10_resilient_client.py
"""

import random
import time
from pydantic import BaseModel


# Conceptual Comments (Step 4):
# 1. Why add jitter to exponential backoff when retrying 429 / AWS ThrottlingException?
#    If 500 users hit a rate limit simultaneously and all retry after an exact 2s delay,
#    they crash the server again (Thundering Herd). Jitter (`random.uniform`) spreads retries out.
# 2. Why should 400 Bad Request / 401 Unauthorized never be retried or routed to fallback?
#    400/401 are deterministic client errors (bad payload or invalid credentials) — retrying
#    or failing over will not fix them and only wastes time/money.


# Step 1: Custom exceptions, LLMCallResult, and full-jitter backoff helper
# FIX 1: Consistent PascalCase `RateLimitOrTransientError` (was `Ratelimit...`).
class RateLimitOrTransientError(Exception):
    pass


class NonRetryableAuthOrBadRequestError(Exception):
    pass


class LLMCallResult(BaseModel):
    model_used: str
    content: str
    input_tokens: int
    output_tokens: int
    cost_usd: float
    attempts: int


def compute_backoff_seconds(
    attempt: int, base_delay: float = 0.1, max_delay: float = 2.0
) -> float:
    ceiling = min(max_delay, base_delay * (2**attempt))
    return random.uniform(0.0, ceiling)


# Step 2: Simulated Provider Adapter
def mock_provider_call(model_name: str, prompt: str, state: dict) -> dict:
    state["calls"] = state.get("calls", 0) + 1
    if prompt == "BAD_AUTH":
        raise NonRetryableAuthOrBadRequestError("401 Invalid AWS IAM/API Key")
    if model_name.startswith("bedrock/") and prompt == "BEDROCK_OUTAGE":
        raise RateLimitOrTransientError("AWS ThrottlingException")
    if model_name.startswith("bedrock/") and state["calls"] <= 2:
        raise RateLimitOrTransientError("429 Too Many Requests")
    return {
        "content": f"[{model_name}] Answer to: {prompt}",
        "input_tokens": 120,
        "output_tokens": 80,
    }


# Step 3: ResilientLLMClient with bounded retries, model fallback, and cost tracking
class ResilientLLMClient:
    def __init__(self, primary_model: str, fallback_model: str, max_retries: int = 2) -> None:
        self.primary_model = primary_model
        self.fallback_model = fallback_model
        self.max_retries = max_retries
        self.total_cost_usd: float = 0.0
        # FIX 2: Fixed typo `sonner` -> `sonnet` so `self.pricing[model_name]` matches!
        self.pricing = {
            "bedrock/anthropic.claude-3-5-sonnet-20240620-v1:0": {"in": 3.00, "out": 15.00},
            "gpt-4o-mini": {"in": 0.15, "out": 0.60},
        }

    def complete(self, prompt: str) -> LLMCallResult:
        total_attempts = 0
        for model_name in (self.primary_model, self.fallback_model):
            state: dict = {}
            # FIX 3: Removed `state["calls"] += 1` (KeyError on empty dict; mock_provider_call already increments it).
            # FIX 4: `range(self.max_retries + 1)` gives 1 initial try + 2 retries = 3 total attempts.
            for attempt in range(self.max_retries + 1):
                total_attempts += 1
                try:
                    resp = mock_provider_call(model_name, prompt, state)
                    rates = self.pricing[model_name]
                    cost_usd = (
                        (resp["input_tokens"] / 1_000_000) * rates["in"]
                        + (resp["output_tokens"] / 1_000_000) * rates["out"]
                    )
                    self.total_cost_usd += cost_usd
                    # FIX 5: Use `=` (not `:`) for kwargs, pass `model_name` (not `self.primary_model`,
                    #        otherwise fallback falsely reports primary), include `content`/`tokens`,
                    #        and use local `cost_usd` & `total_attempts` (not `self.*`).
                    return LLMCallResult(
                        model_used=model_name,
                        content=resp["content"],
                        input_tokens=resp["input_tokens"],
                        output_tokens=resp["output_tokens"],
                        cost_usd=round(cost_usd, 6),
                        attempts=total_attempts,
                    )
                except NonRetryableAuthOrBadRequestError:
                    # FIX 6: Explicitly fail fast on 400/401 — never retry or fall back.
                    raise
                except RateLimitOrTransientError:
                    if attempt < self.max_retries:
                        # FIX 7: Fixed typo `attemp` -> `attempt` (NameError).
                        time.sleep(compute_backoff_seconds(attempt))
                    else:
                        # FIX 8: Break inner retry loop cleanly to fall back to next model.
                        break

        # FIX 9: Raise explicit error if both primary and fallback providers fail.
        raise RuntimeError("All providers exhausted")


# Step 4: Test Driver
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
