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


# TODO Step 1: Define `InvoiceExtraction` (with subtotal + tax == total @model_validator),
#             `ExtractRequest`, and `ExtractResponse`


# TODO Step 2: Implement token budget check + `extract_with_resilience(raw_text: str)`
#             handling `SIMULATE_BAD_MATH` (self-heal retry) and `SIMULATE_OUTAGE` (fallback)


# TODO Step 3: Initialize `app = FastAPI(...)`, metrics dict, and routes:
# - POST /extract
# - GET  /metrics
# - POST /extract/stream (SSE)


# TODO Step 4: Manually type the 4 pytest test functions from `11_phase1_capstone.md`
