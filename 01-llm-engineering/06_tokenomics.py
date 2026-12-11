"""
Lesson 6: Tokenomics, Context Windows & The Attention Mechanism
Assignment Guide: 01-llm-engineering/06_tokenomics.md

Run:
    python 01-llm-engineering/06_tokenomics.py
"""

import tiktoken
from pydantic import BaseModel, Field


# TODO Conceptual Comment (Step 4):
# 1. Why are output tokens priced 3x-5x higher than input tokens by LLM providers?
# 2. What is the "Lost in the Middle" phenomenon in long context windows?


# TODO Step 1: Write `count_tokens(text: str, encoding_name: str = "o200k_base") -> int`
#             and `inspect_tokens(text: str, encoding_name: str = "o200k_base") -> list[str]`


# TODO Step 2: Define `ModelPricing` and `BudgetReport` Pydantic models


# TODO Step 3: Write `estimate_prompt_budget(prompt: str, expected_output_tokens: int, pricing: ModelPricing) -> BudgetReport`


# TODO Step 4: Inspect BPE token splits and benchmark 4 prompts across 2 ModelPricing configs
if __name__ == "__main__":
    print("Start with Step 1 in 01-llm-engineering/06_tokenomics.md!")
