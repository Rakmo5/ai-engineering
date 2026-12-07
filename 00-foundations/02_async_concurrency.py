"""
Lesson 2: AsyncIO & Concurrent Programming in Python
Assignment Guide: 00-foundations/02_async_concurrency.md

Follow the TODO steps one by one and run:
    python 00-foundations/02_async_concurrency.py
"""

import asyncio
import random
import time


# TODO Conceptual Comment (Step 4):
# 1. What happens in production AI systems if Semaphore is omitted?

# we might overload the system resource , semaphore decides how many instances or users could simultaneously access the resource
# 2. Why must asyncio.wait_for be placed INSIDE `async with sem:`?
# so that when tasks are waiting due to semaphore limit , their timer is paused stopping the system from timing out
# TODO Step 1: Write `async def mock_api_call(item_id: int) -> dict`
# - Sleep random.uniform(0.2, 1.5) via asyncio.sleep
# - Raise RuntimeError for 2 specific item_ids (e.g., 4 and 11)
# - Otherwise return a dict with item_id and delay

async def mock_api_call(item_id: int) -> dict:
    await asyncio.sleep(random.uniform(0.2, 1.5))
    if item_id == 4 or item_id == 11:
        raise RuntimeError(f"Machine jammed on item {item_id}")
    return f"item #{item_id} executed"

# TODO Step 2: Write `async def bounded_fetch(item_id: int, sem: asyncio.Semaphore) -> dict`
# - Acquire `async with sem:`
# - Call `await asyncio.wait_for(mock_api_call(item_id), timeout=1.0)`
# - Catch asyncio.TimeoutError and Exception cleanly, returning status dicts

async def bounded_fetch(item_id: int,sem:asyncio.Semaphore)->dict:
    async with sem:
        try:
            result = await asyncio.wait_for(mock_api_call(item_id),timeout=1.0)
            return {"id":item_id,"status":"ok","data":result}
        except asyncio.TimeoutError:
            return {"id":item_id,"status":"timeout","error":
                "Timed out"}
        except Exception as exc:
            return {"id": item_id,"status":"error","error":str
            (exc)}
            
# TODO Step 3: Write `async def run_batch(total_items: int = 15, max_concurrency: int = 5) -> None`
# - Measure wall-clock time with time.perf_counter()
# - Run all 15 calls via asyncio.gather(...)
# - Print summary counts (ok, timeout, error) and total elapsed seconds

async def run_batch(total_items: int = 15, max_concurrency: int = 5) -> None:
    start = time.perf_counter()
    sem = asyncio.Semaphore(max_concurrency)
    
    tasks = [bounded_fetch(item_id,sem) for item_id in range(total_items)]
    results = await asyncio.gather(*tasks)
    
    elapsed = time.perf_counter()-start
    print(f"Executed {total_items} items in {elapsed:.2f}seconds")
    
    ok_count = sum(1 for r in results if r["status"]=="ok")
    timeout_count = sum(1 for r in results if r["status"]=="timeout")
    error_count = sum(1 for r in results if r["status"]=="error")
    
    print (f"Summary Counts: ok={ok_count}, timeout={timeout_count}, error={error_count}")
if __name__ == "__main__":
    asyncio.run(run_batch())
