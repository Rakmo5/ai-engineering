# Assignment 02: AsyncIO & Bounded Concurrency (Code-Along Guide)

* **Target file to edit:** `00-foundations/02_async_concurrency.py`
* **Video to watch first:** [Asyncio in Python - Full Tutorial](https://www.youtube.com/watch?v=Qb9s3UiMSTA)
* **Run command:** `python 00-foundations/02_async_concurrency.py`
* **Goal:** Run 15 simulated async API calls concurrently, capped at **5 active calls at a time** (`Semaphore(5)`), with a **1.0s per-call timeout**, without letting 2 failures crash the rest of the batch.

---

## 1. Quick Syntax Reference (Read First!)

### Worked Example (Different Domain: `brew_drink`)
Read how `async def`, `await`, `Semaphore`, `wait_for`, and `gather` fit together:

```python
import asyncio
import time

async def brew_drink(drink_id: int) -> str:
    await asyncio.sleep(0.5)  # Non-blocking wait (NEVER use time.sleep in async!)
    if drink_id == 3:
        raise RuntimeError(f"Machine jammed on drink {drink_id}")
    return f"Drink #{drink_id} ready"


async def safe_worker(drink_id: int, sem: asyncio.Semaphore) -> dict:
    # Semaphore caps how many workers enter this block at the same time
    async with sem:
        try:
            # wait_for cancels the call if it takes longer than 1.0 second
            result = await asyncio.wait_for(brew_drink(drink_id), timeout=1.0)
            return {"id": drink_id, "status": "ok", "data": result}
        except asyncio.TimeoutError:
            return {"id": drink_id, "status": "timeout", "error": "Timed out"}
        except Exception as exc:
            return {"id": drink_id, "status": "error", "error": str(exc)}


async def main() -> None:
    start = time.perf_counter()
    sem = asyncio.Semaphore(2)  # Max 2 drinks brewing simultaneously

    tasks = [safe_worker(i, sem) for i in range(1, 6)]
    results = await asyncio.gather(*tasks)

    elapsed = time.perf_counter() - start
    print(f"Finished 5 drinks in {elapsed:.2f}s")
    for r in results:
        print(r)

if __name__ == "__main__":
    asyncio.run(main())
```

### Why This Pattern Matters
* **Why `async with sem:` goes INSIDE `safe_worker`:** Creating 15 coroutines is instant; we only limit how many are *actively executing* at once.
* **Why `asyncio.wait_for` goes INSIDE `async with sem:`:** If `wait_for` were outside `sem`, a task waiting in line for the semaphore would waste its timeout budget before it even started running!

---

## 2. Your Step-by-Step Milestones

Open `00-foundations/02_async_concurrency.py` and build **one step at a time**:

### Step 1: Write `mock_api_call(item_id: int) -> dict`
* Mark it `async def`.
* Pick a simulated latency using `random.uniform(0.2, 1.5)` (make sure some items exceed `1.0s` so your timeout logic gets tested!).
* `await asyncio.sleep(delay)`
* For 2 specific IDs (for example `item_id in (4, 11)`), `raise RuntimeError(f"API failure for item {item_id}")`.
* Otherwise return `{"item_id": item_id, "delay": round(delay, 2), "payload": f"data-{item_id}"}`.

### Step 2: Write `bounded_fetch(item_id: int, sem: asyncio.Semaphore) -> dict`
* Use `async with sem:` to enforce max 5 concurrent calls.
* Inside `async with sem:`, wrap `mock_api_call(item_id)` with `await asyncio.wait_for(..., timeout=1.0)`.
* Catch `asyncio.TimeoutError` and `Exception` so a single failure returns a clean status dict (`"status": "timeout"` or `"status": "error"`) instead of crashing the batch.
* On success, return `{"item_id": item_id, "status": "ok", "result": result}`.

### Step 3: Write `run_batch(total_items: int = 15, max_concurrency: int = 5) -> None`
* Record `start = time.perf_counter()`.
* Create `sem = asyncio.Semaphore(max_concurrency)`.
* Schedule all `total_items` calls concurrently using `asyncio.gather(*(bounded_fetch(i, sem) for i in range(1, total_items + 1)))`.
* Calculate `elapsed = time.perf_counter() - start`.
* Count and print:
  * How many **succeeded**, **timed out**, and **failed**.
  * Total elapsed wall-clock time (should be roughly **2–4 seconds**, vs ~12+ seconds if run sequentially!).

### Step 4: Entry Point & Conceptual Comment
* Run `asyncio.run(run_batch())` inside `if __name__ == "__main__":`.
* Add a 3-line comment at the top of the file explaining:
  1. What happens in production AI systems if `Semaphore` is omitted?
  2. Why `asyncio.wait_for` must be placed **inside** `async with sem:` rather than outside?
