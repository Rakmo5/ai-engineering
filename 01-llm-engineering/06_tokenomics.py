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
# Input tokens are written in one go while output token are generated one token at time requiring a one full pass through the model for individual token
# 2. What is the "Lost in the Middle" phenomenon in long context windows?
# In long context winndows , models lose the track of the information , the retain the initial info and the info at end but the info in middel is lost or not paid much attention to , this can cause problems , like lets say important dates or the important infp could be missed by AI . for this use schemantic search with optimal chunk size


# TODO Step 1: Write `count_tokens(text: str, encoding_name: str = "o200k_base") -> int`
#             and `inspect_tokens(text: str, encoding_name: str = "o200k_base") -> list[str]`
def count_tokens(text:str,encoding_name:str="o200k_base")->int:
    encoding=tiktoken.get_encoding(encoding_name)
    return len(encoding.encode(text))

def inspect_tokens(text:str,encoding_name:str="o200k_base")->list[str]:
    encoding=tiktoken.get_encoding(encoding_name)
    token_ids = encoding.encode(text)
    return [encoding.decode([tid]) for tid in token_ids]
# TODO Step 2: Defin `ModelPricing` and `BudgetReport` Pydantic models

class ModelPricing(BaseModel):
    model_name: str = Field(...)
    # FIX: Removed `eg=` (not a valid Pydantic v2 parameter; causes deprecation warning).
    context_window: int = Field(..., gt=0)
    input_per_1m_usd: float = Field(..., ge=0.0)
    output_per_1m_usd: float = Field(..., ge=0.0)
    
class BudgetReport(BaseModel):
    model_name: str
    input_tokens: int
    expected_output_tokens: int
    total_tokens: int
    fits_context_window: bool
    estimated_cost_usd: float
    
# TODO Step 3: Write `estimate_prompt_budget(prompt: str, expected_output_tokens: int, pricing: ModelPricing) -> BudgetReport`
def estimate_prompt_budget(prompt:str,expected_output_tokens:int,pricing:ModelPricing)->BudgetReport:
    input_tokens = count_tokens(prompt)
    total_tokens = input_tokens + expected_output_tokens
    fits_context_window = total_tokens <= pricing.context_window
    estimated_cost_usd = (input_tokens/1000000)*pricing.input_per_1m_usd+(expected_output_tokens/1000000)*pricing.output_per_1m_usd
    # FIX: Pydantic BaseModel requires keyword arguments (field=value) for all fields.
    return BudgetReport(
        model_name=pricing.model_name,
        input_tokens=input_tokens,
        expected_output_tokens=expected_output_tokens,
        total_tokens=total_tokens,
        fits_context_window=fits_context_window,
        estimated_cost_usd=round(estimated_cost_usd, 6),
    )

# Step 4: Pre-written test driver (fix the 2 bugs above, then run this file!)
if __name__ == "__main__":
    sample = "ChatGPT vs PostgreSQL jsonb <=> vector"
    print("BPE Token Pieces:", inspect_tokens(sample))
    print("Sample Token Count:", count_tokens(sample), "\n")

    models = [
        ModelPricing(
            model_name="gpt-4o-mini",
            context_window=128_000,
            input_per_1m_usd=0.15,
            output_per_1m_usd=0.60,
        ),
        ModelPricing(
            model_name="claude-3-5-sonnet",
            context_window=200_000,
            input_per_1m_usd=3.00,
            output_per_1m_usd=15.00,
        ),
    ]

    prompts = {
        "1. Short question": "Explain what BPE tokenization is in 2 sentences.",
        "2. Dense JSON": '{"users": [{"id": 1, "role": "admin", "flags": [true, false]}]}',
        "3. Repetitive": "hello " * 500,
        "4. Overflow (>128k)": "word " * 130_000,
    }

    for label, text in prompts.items():
        print(f"=== {label} ===")
        for m in models:
            report = estimate_prompt_budget(text, expected_output_tokens=500, pricing=m)
            print(
                f"  {report.model_name:18s} | in={report.input_tokens:6d} | "
                f"total={report.total_tokens:6d} | fits={str(report.fits_context_window):5s} | "
                f"cost=${report.estimated_cost_usd:.6f}"
            )
