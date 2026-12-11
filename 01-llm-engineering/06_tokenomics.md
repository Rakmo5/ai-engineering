# Assignment 06: Tokenomics, Context Windows & The Attention Mechanism

* **Target file to edit:** `01-llm-engineering/06_tokenomics.py`
* **Video to watch:** [[1hr Talk] Intro to Large Language Models — Andrej Karpathy](https://www.youtube.com/watch?v=zjkBMFhNj_g) *(Watch `00:00:00 -> 00:30:00` for LLM fundamentals, context windows & scaling; skip jailbreaks section for Phase 9)*
* **Official Tool Docs:** [OpenAI tiktoken](https://github.com/openai/tiktoken)
* **Run command:** `python 01-llm-engineering/06_tokenomics.py`
* **Goal:** Build a **Prompt Budget & Cost Estimator** using `tiktoken` (BPE tokenization) that counts exact tokens, detects context-window overflow, and calculates USD cost per request before sending anything to an LLM API.

---

## 1. Quick Syntax Reference (Read First!)

LLMs do **not** read characters or words—they read **tokens** (sub-word chunks built by Byte Pair Encoding, ~4 characters or ~0.75 words on average in English).

### Worked Example (Different Domain: `TokenCounter` for Customer Support Logs)
Look at how `tiktoken` works in Python (already installed in your environment):

```python
import tiktoken

# Load the tokenizer for modern OpenAI models (o200k_base for gpt-4o / gpt-4o-mini)
encoding = tiktoken.get_encoding("o200k_base")

text = "Hello! Error 504: Gateway Timeout."
token_ids = encoding.encode(text)          # List of integer IDs
decoded_tokens = [encoding.decode([tid]) for tid in token_ids]

print("Token count:", len(token_ids))
print("Token pieces:", decoded_tokens)     # See exact sub-word splits!
```

### Why Tokenomics Matters in Production AI
1. **Cost Math:** Pricing is per **1 Million (1M)** tokens (`cost = (tokens / 1_000_000) * price_per_1m`). Output tokens are usually **3x–5x more expensive** than input tokens!
2. **Context Window Truncation:** Every model has a hard ceiling (e.g., `128,000` tokens). Plus, the **"Lost in the Middle"** effect means accuracy drops when critical facts sit in the middle of huge 80k-token prompts.
3. **Code vs. Prose Trap:** JSON braces, whitespace, and non-English scripts burn far more tokens per word than plain English!

---

## 2. Your Step-by-Step Milestones

Open `01-llm-engineering/06_tokenomics.py` and build **one step at a time**:

### Step 1: Token Counter Helper (`count_tokens`)
* Write `def count_tokens(text: str, encoding_name: str = "o200k_base") -> int:`
* Use `tiktoken.get_encoding(encoding_name)` and return `len(encoding.encode(text))`.
* Also write `def inspect_tokens(text: str, encoding_name: str = "o200k_base") -> list[str]:` that returns the list of decoded string pieces (`[encoding.decode([tid]) for tid in ...]`).

### Step 2: Pydantic Contract for Pricing & Budget (`ModelPricing` & `BudgetReport`)
* `ModelPricing(BaseModel)`:
  * `model_name: str`
  * `context_window: int` (e.g., `128_000`)
  * `input_per_1m_usd: float` (e.g., `0.15` for `gpt-4o-mini`, `3.00` for `claude-3-5-sonnet`)
  * `output_per_1m_usd: float` (e.g., `0.60` for `gpt-4o-mini`, `15.00` for `claude-3-5-sonnet`)
* `BudgetReport(BaseModel)`:
  * `model_name: str`
  * `input_tokens: int`
  * `expected_output_tokens: int`
  * `total_tokens: int`
  * `fits_context_window: bool`
  * `estimated_cost_usd: float`

### Step 3: Estimator Function (`estimate_prompt_budget`)
* Write `def estimate_prompt_budget(prompt: str, expected_output_tokens: int, pricing: ModelPricing) -> BudgetReport:`
* Calculate `input_tokens = count_tokens(prompt)`.
* `total_tokens = input_tokens + expected_output_tokens`.
* `fits_context_window = total_tokens <= pricing.context_window`.
* Compute `estimated_cost_usd` using:
  `(input_tokens / 1_000_000) * pricing.input_per_1m_usd + (expected_output_tokens / 1_000_000) * pricing.output_per_1m_usd`.

### Step 4: Benchmark 4 Prompts & Conceptual Comment
In `if __name__ == "__main__":`:
1. Print `inspect_tokens("ChatGPT vs PostgreSQL jsonb <=> vector")` to see how BPE splits code/symbols.
2. Benchmark **4 prompts** (e.g., short question, dense JSON payload, repetitive text, and a huge simulated `130_000`-word prompt to prove `fits_context_window == False`!) against two `ModelPricing` configs (`gpt-4o-mini` and `claude-3-5-sonnet`).
3. Add a 2-line conceptual comment at the top:
   * *Why are output tokens priced 3x–5x higher than input tokens?*
   * *What is the "Lost in the Middle" phenomenon in long context windows?*
