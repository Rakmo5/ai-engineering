"""
Lesson 10: Provider Abstraction, AWS Bedrock & Resilient Retries
Assignment Guide: 01-llm-engineering/10_resilient_client.md

Run:
    python 01-llm-engineering/10_resilient_client.py
"""

import random
import time
from pydantic import BaseModel


# TODO Conceptual Comment (Step 4):
# 1. Why add jitter to exponential backoff when retrying 429 / AWS ThrottlingException?
# 2. Why should 400 Bad Request / 401 Unauthorized never be retried or routed to fallback?


# TODO Step 1: Define custom exceptions (`RateLimitOrTransientError`, `NonRetryableAuthOrBadRequestError`),
#             `LLMCallResult(BaseModel)`, and `compute_backoff_seconds(...)` with full jitter


# TODO Step 2: Implement `mock_provider_call(model_name: str, prompt: str, state: dict) -> dict`


# TODO Step 3: Implement `ResilientLLMClient` with bounded retries, model fallback, and `total_cost_usd` tracking


# TODO Step 4: Manually type the `if __name__ == "__main__":` test driver from `10_resilient_client.md`
