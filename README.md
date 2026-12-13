# 🧠 AI Engineering & Autonomous Agents: 0 to Production Roadmap

Welcome to my personal **AI Engineering & Autonomous Agents** workspace and repository! This repo contains a comprehensive, **60-module production curriculum** covering the end-to-end lifecycle of modern Generative AI systems: from tokenomics, advanced hybrid RAG, and rigorous evaluations to LangGraph stateful loops, multi-agent swarms, Model Context Protocol (MCP), and enterprise security guardrails.

<p align="left">
  <img src="https://img.shields.io/badge/AI%20Engineering-9%20%2F%2060%20Completed-indigo?style=for-the-badge&logo=openai" alt="Modules Completed">
  <img src="https://img.shields.io/badge/Framework-LangGraph%20%7C%20FastMCP%20%7C%20FastAPI-blue?style=for-the-badge" alt="Framework">
  <img src="https://img.shields.io/badge/Focus-Production%20Agents%20%7C%20Advanced%20RAG-darkgreen?style=for-the-badge" alt="Focus">
  <img src="https://img.shields.io/badge/Track-0%20to%20Production%20Hero-purple?style=for-the-badge" alt="Track">
</p>

---

## 📊 Progress Dashboard

Track my interactive progress through the 11 phases of AI Engineering below:

<p align="left">
  <img src="./progress.svg" alt="AI Engineering Progress" width="400">
</p>

| Phase | Modules Completed | Progress Percentage | Status |
| :--- | :---: | :---: | :---: |
| **Phase 0**: Engineering Foundations & Modern Python Backend (Lessons 1–5) | 5 / 5 | 100.0% | 🏆 Completed |
| **Phase 1**: LLM Application Engineering & Structured Outputs (Lessons 6–11) | 4 / 6 | 66.7% | 🟢 Active |
| **Phase 2**: Advanced Retrieval-Augmented Generation (RAG) (Lessons 12–19) | 0 / 8 | 0.0% | ⚪ Not Started |
| **Phase 3**: RAG & LLM Evaluation Frameworks (Lessons 20–24) | 0 / 5 | 0.0% | ⚪ Not Started |
| **Phase 4**: Function Calling & The Agent Loop (Lessons 25–29) | 0 / 5 | 0.0% | ⚪ Not Started |
| **Phase 5**: Stateful Workflows with LangGraph (Lessons 30–36) | 0 / 7 | 0.0% | ⚪ Not Started |
| **Phase 6**: Multi-Agent Architectures & Autonomous Swarms (Lessons 37–42) | 0 / 6 | 0.0% | ⚪ Not Started |
| **Phase 7**: Model Context Protocol (MCP) Ecosystem (Lessons 43–46) | 0 / 4 | 0.0% | ⚪ Not Started |
| **Phase 8**: Production Engineering & System Scalability (Lessons 47–52) | 0 / 6 | 0.0% | ⚪ Not Started |
| **Phase 9**: AI Security, Red Teaming & Responsible Autonomy (Lessons 53–56) | 0 / 4 | 0.0% | ⚪ Not Started |
| **Phase 10**: Capstone: Production Autonomous Research & Synthesis Agent (Lessons 57–60) | 0 / 4 | 0.0% | ⚪ Not Started |
| **TOTAL** | **9 / 60** | **15.0%** | **🧠 Engineering Grind** |

> 📱 **1-Tap Interactive Mobile Checklist**: You can directly check off completed lessons on your phone anytime:  
> 👉 [**Open Interactive Checkbox Issue #1**](https://github.com/Rakmo5/ai-engineering/issues/1)

---

## 🎯 Current Target Module (Study & Implement on the Go)

> **📱 Mobile Dashboard**: Watch your current video lesson, review the key interview concepts, and complete the hands-on engineering task straight from your phone or laptop!

### **Lesson #10: [Provider Abstraction, AWS Bedrock & Cost Tracking (LiteLLM / boto3)](https://www.youtube.com/watch?v=TsLiW91GjPM)**
* **Phase:** `Phase 1` | **Category:** `Resilience & Cost`
* **Core Concepts & Interview Skills:** `LiteLLM, AWS Bedrock boto3 Converse API, Claude 3.5 Sonnet on AWS, exponential backoff with jitter, rate limit backoff (429), cost calculation`

#### 🎥 Video & Documentation Resources
* ▶️ **Primary Video Resource:** [Watch Lesson #10 Video Tutorial](https://www.youtube.com/watch?v=TsLiW91GjPM)
* 📖 **Official Reference / Documentation:** [Read Documentation / Guide](https://explore.skillbuilder.aws/learn/course/external/view/elearning/17539/amazon-bedrock-getting-started)

#### 🛠️ Hands-On Practice Task
> **Assignment:** Build a wrapper that falls back across providers (OpenAI / AWS Bedrock Claude 3.5 Sonnet) while tracking exact USD cost.

---


## 📚 Repository Structure
```text
ai-engineering/
├── 00-foundations/             # Python typing, AsyncIO, Pydantic v2, REST & SQL
├── 01-llm-engineering/         # Tokenomics, Prompt versioning, Structured outputs & LiteLLM
├── 02-advanced-rag/            # Chunking, Embeddings, Hybrid search (BM25+Dense), Reranking & Citations
├── 03-evaluations/             # Golden test sets, Ragas, DeepEval, LLM-as-a-judge & Latency/Cost
├── 04-tool-calling/            # Function calling schemas, Safe execution, Idempotency & Confirmation gates
├── 05-langgraph-workflows/     # StateGraph, Nodes, Edges, MemorySaver, Human-in-the-loop & Time travel
├── 06-multi-agent-systems/     # Supervisor/Worker, Swarm handoffs, Reflection/Critique & Budget governors
├── 07-mcp-servers/             # FastMCP custom servers, stdio/SSE transports, Tools/Resources/Prompts
├── 08-production-fastapi/      # Async FastAPI, PostgreSQL persistence, Redis queue & Docker Compose
├── 09-security-guardrails/     # Prompt injection defenses, Sandboxing, OWASP LLM Top 10 & Audit logging
├── 10-capstone-agent/          # Full-stack Autonomous Research & Synthesis Agent with API & UI
├── notes/                      # Architectural cheat-sheets, pattern summaries & design diagrams
├── templates/                  # Learning log template, problem statement template & eval rubrics
├── AI_Engineering_Roadmap.xlsx # Master tracking spreadsheet with openpyxl formatting
├── generate_readme.py          # Auto-generates README.md, animated progress.svg & syncs with GitHub Issue #1
├── progress.svg                # Dynamic animated progress bar
├── sync.bat                    # 1-click Windows sync script (pull -> sync -> commit -> push)
└── requirements.txt            # All required Python packages
```

---

## 📂 Complete 60-Module Learning Path


<details>
<summary><b>🛠️ Phase 0: Engineering Foundations & Modern Python Backend (Lessons 1–5) (5/5 Completed)</b></summary>
<br>

| No. | Module Name | Key Concepts | Primary Video Link | Official Docs | Practice Task | Checkbox Status |
| :---: | :--- | :--- | :---: | :---: | :--- | :---: |
| 1 | Modern Python Typing, Pydantic v2 & Data Contracts | `BaseModel, Field, model_validator, strict typing, serialization/deserialization, error handling` | [Watch Video](https://www.youtube.com/watch?v=Vj-iU-8_xLs) | [Read Docs](https://docs.pydantic.dev/latest/) | Write a strict Pydantic v2 model for an LLM extraction schema with nested structures and custom validators. | `[x]` ✅ Completed |
| 2 | AsyncIO & Concurrent Programming in Python | `Event loop, async/await, asyncio.gather, TaskGroup, handling race conditions, timeouts` | [Watch Video](https://www.youtube.com/watch?v=Qb9s3UiMSTA) | [Read Docs](https://docs.python.org/3/library/asyncio.html) | Build an asynchronous batch fetcher that runs concurrent API calls with a semaphore limit of 5. | `[x]` ✅ Completed |
| 3 | RESTful APIs & FastAPI Architecture | `APIRouter, dependency injection (Depends), request/response lifecycle, middleware, status codes` | [Watch Video](https://www.youtube.com/watch?v=0sOvCWFmrtA) | [Read Docs](https://fastapi.tiangolo.com/tutorial/) | Build a FastAPI microservice with GET/POST endpoints, dependency injection, and Pydantic validation. | `[x]` ✅ Completed |
| 4 | PostgreSQL, Relational Data & pgvector Foundations | `Relational schemas, indexing (B-Tree vs GIN), ACID transactions, connection pools, vector cosine distance` | [Watch Video](https://www.youtube.com/watch?v=qw--VYLpxG4) | [Read Docs](https://github.com/pgvector/pgvector) | Design a PostgreSQL schema for conversation threads and messages with foreign key constraints and pgvector index. | `[x]` ✅ Completed |
| 5 | Phase 0 Checkpoint: Integrated Async REST Backend | `FastAPI + Async SQLAlchemy/SQLModel + Pydantic validation + unit testing with Pytest` | [Watch Video](https://www.youtube.com/watch?v=T0JXFhJ7pM0) | [Read Docs](https://sqlmodel.tiangolo.com/) | Implement an end-to-end async CRUD service with automated pytest fixtures and clean exception handlers. | `[x]` ✅ Completed |

</details>

<details>
<summary><b>⚡ Phase 1: LLM Application Engineering & Structured Outputs (Lessons 6–11) (4/6 Completed)</b></summary>
<br>

| No. | Module Name | Key Concepts | Primary Video Link | Official Docs | Practice Task | Checkbox Status |
| :---: | :--- | :--- | :---: | :---: | :--- | :---: |
| 6 | Tokenomics, Context Windows & The Attention Mechanism | `BPE tokenization, tiktoken, context window degradation, token pricing, lost in the middle phenomenon` | [Watch Video](https://www.youtube.com/watch?v=zjkBMFhNj_g) | [Read Docs](https://github.com/openai/tiktoken) | Measure token usage across 5 prompts using tiktoken and build a prompt budget estimator. | `[x]` ✅ Completed |
| 7 | Prompt Engineering, Roles & Few-Shot In-Context Learning | `System vs User vs Assistant vs Tool messages, few-shot prompting, chain-of-thought (CoT), prompt versioning` | [Watch Video](https://www.youtube.com/watch?v=jC4v5AS4RIM) | [Read Docs](https://learnprompting.org/) | Implement dynamic few-shot prompt templates with Jinja2 and version them systematically in Git. | `[x]` ✅ Completed |
| 8 | Structured Outputs & JSON Schema Enforcement | `OpenAI strict mode, grammar-constrained sampling, Instructor library, JSON schema generation` | [Watch Video](https://www.youtube.com/watch?v=yj-wSRJwrrc) | [Read Docs](https://developers.openai.com/api/docs/guides/structured-outputs) | Extract structured entity records (companies, funding, dates) from messy unstructured text with 100% schema compliance. | `[x]` ✅ Completed |
| 9 | Streaming Responses & SSE (Server-Sent Events) | `Token streaming chunks, async generators, SSE protocol in FastAPI, user experience latency` | [Watch Video](https://www.youtube.com/watch?v=pnK1O_FCM9w) | [Read Docs](https://fastapi.tiangolo.com/advanced/custom-response/#streamingresponse) | Build a FastAPI endpoint that streams LLM tokens to the client over Server-Sent Events with stop words. | `[x]` ✅ Completed |
| 10 | Provider Abstraction, AWS Bedrock & Cost Tracking (LiteLLM / boto3) | `LiteLLM, AWS Bedrock boto3 Converse API, Claude 3.5 Sonnet on AWS, exponential backoff with jitter, rate limit backoff (429), cost calculation` | [Watch Video](https://www.youtube.com/watch?v=TsLiW91GjPM) | [Read Docs](https://explore.skillbuilder.aws/learn/course/external/view/elearning/17539/amazon-bedrock-getting-started) | Build a wrapper that falls back across providers (OpenAI / AWS Bedrock Claude 3.5 Sonnet) while tracking exact USD cost. | `[ ]` ⚪ Not Started |
| 11 | Phase 1 Capstone: Enterprise Extraction Microservice | `Pydantic + Structured Outputs + LiteLLM + Streaming + Cost monitoring + Prometheus latency tracking` | [Watch Video](https://www.youtube.com/watch?v=rV3HJ4LEZ7k) | [Read Docs](https://platform.openai.com/docs/guides/production-best-practices) | Deploy a production-ready extraction API that validates invoices, records latencies, and logs usage metrics. | `[ ]` ⚪ Not Started |

</details>

<details>
<summary><b>🔍 Phase 2: Advanced Retrieval-Augmented Generation (RAG) (Lessons 12–19) (0/8 Completed)</b></summary>
<br>

| No. | Module Name | Key Concepts | Primary Video Link | Official Docs | Practice Task | Checkbox Status |
| :---: | :--- | :--- | :---: | :---: | :--- | :---: |
| 12 | Document Ingestion, Parsing & Multimodal Extraction | `PDF layout parsing, OCR, tables & formulas handling, Unstructured / LlamaParse / PyMuPDF` | [Watch Video](https://www.youtube.com/watch?v=2TJxpyO3ei4) | [Read Docs](https://docs.llamaindex.ai/en/stable/module_guides/loading/documents_and_nodes/) | Ingest complex 2-column PDFs with tables and extract clean structured markdown nodes. | `[ ]` ⚪ Not Started |
| 13 | Chunking Strategies: Semantic, Recursive & Parent-Child | `Fixed vs Recursive character splitting, semantic boundary chunking, small-to-big / parent-child chunks` | [Watch Video](https://www.youtube.com/watch?v=8OJC21T2SL4) | [Read Docs](https://python.langchain.com/docs/how_to/#text-splitters) | Compare chunk coherence between recursive splitting and semantic similarity chunking on legal documents. | `[ ]` ⚪ Not Started |
| 14 | Dense Embeddings & Vector Stores (Qdrant / Chroma / pgvector) | `Transformer embeddings, dimensionality, HNSW graph indexing, distance metrics (Cosine vs Dot vs L2)` | [Watch Video](https://www.youtube.com/watch?v=QdDoFfkVkcw) | [Read Docs](https://qdrant.tech/documentation/concepts/) | Index 1,000 document chunks into a local vector database and query with metadata payload filters. | `[ ]` ⚪ Not Started |
| 15 | Sparse Lexical Retrieval & BM25 / SPLADE | `Term frequency, inverse document frequency (TF-IDF), BM25 scoring, exact keyword matches, vocabulary mismatch` | [Watch Video](https://www.youtube.com/watch?v=ruBm9WywevM) | [Read Docs](https://github.com/dorianbrown/rank_bm25) | Implement BM25 search over a technical documentation corpus and compare results with dense vector search. | `[ ]` ⚪ Not Started |
| 16 | Hybrid Search & Reciprocal Rank Fusion (RRF) | `Combining dense + sparse scores, rank normalization, Reciprocal Rank Fusion formula, alpha weighting` | [Watch Video](https://www.youtube.com/watch?v=XvKiTfd6Xvo) | [Read Docs](https://www.elastic.co/what-is/hybrid-search) | Build an RRF fusion function that merges BM25 ranked lists and dense vector top-k lists into a unified ranking. | `[ ]` ⚪ Not Started |
| 17 | Cross-Encoder Reranking (Cohere & BGE-Reranker) | `Bi-encoders vs Cross-encoders, attention across query-document pairs, latency vs precision trade-off` | [Watch Video](https://www.youtube.com/watch?v=Uh9bYiVrW_s) | [Read Docs](https://docs.cohere.com/docs/rerank) | Integrate Cohere/BGE reranker on top of hybrid retrieval and benchmark the top-3 relevance improvement. | `[ ]` ⚪ Not Started |
| 18 | Query Understanding: HyDE, Multi-Query & Step-Back | `Hypothetical Document Embeddings (HyDE), sub-query decomposition, query expansion, step-back prompting` | [Watch Video](https://www.youtube.com/watch?v=v_BnBEubv58) | [Read Docs](https://docs.llamaindex.ai/en/stable/examples/query_transformations/HyDEQueryTransformDemo/) | Implement a query transform pipeline that generates 3 search sub-queries and aggregates multi-perspective results. | `[ ]` ⚪ Not Started |
| 19 | Grounded Answer Synthesis, Citations & Bedrock Knowledge Bases | `In-context citation markers [1], passage grounding, preventing hallucinations, Bedrock Knowledge Bases vs custom RAG` | [Watch Video](https://www.youtube.com/watch?v=hnyDDfo8e9Q) | [Read Docs](https://explore.skillbuilder.aws/learn/course/external/view/elearning/17590/building-generative-ai-applications-using-amazon-bedrock) | Build an answering engine with strict citations; compare custom Qdrant pipeline against Bedrock Knowledge Bases. | `[ ]` ⚪ Not Started |

</details>

<details>
<summary><b>📊 Phase 3: RAG & LLM Evaluation Frameworks (Lessons 20–24) (0/5 Completed)</b></summary>
<br>

| No. | Module Name | Key Concepts | Primary Video Link | Official Docs | Practice Task | Checkbox Status |
| :---: | :--- | :--- | :---: | :---: | :--- | :---: |
| 20 | Golden Dataset Construction & Evaluation Strategy | `Synthetic test generation, human-annotated ground truths, domain-specific test suites, failure modes taxonomy` | [Watch Video](https://www.youtube.com/watch?v=5fp6e5nhJRk) | [Read Docs](https://docs.ragas.io/en/latest/concepts/testset_generation.html) | Create a 30-sample golden evaluation dataset containing question, ground truth answer, and verified source chunks. | `[ ]` ⚪ Not Started |
| 21 | Retrieval Metrics: Precision@K, Recall@K & MRR | `Ranking evaluation, Mean Reciprocal Rank (MRR), Normalized Discounted Cumulative Gain (NDCG), Hit Rate` | [Watch Video](https://www.youtube.com/watch?v=9evIzHs9d60) | [Read Docs](https://en.wikipedia.org/wiki/Mean_reciprocal_rank) | Write a standalone Python script to calculate Hit Rate@3, Recall@5, and MRR for a RAG retrieval pipeline. | `[ ]` ⚪ Not Started |
| 22 | Generation Metrics with Ragas & DeepEval | `Faithfulness, Answer Relevance, Context Precision, Context Recall, hallucination scoring` | [Watch Video](https://www.youtube.com/watch?v=5fp6e5nhJRk) | [Read Docs](https://docs.ragas.io/en/latest/concepts/metrics/available_metrics/) | Run Ragas against baseline dense search vs hybrid+reranker search and output quantitative comparison scores. | `[ ]` ⚪ Not Started |
| 23 | LLM-as-a-Judge: Design, Calibration & Biases | `Pairwise vs point-wise evaluation, grading rubrics, position bias, verbosity bias, self-enhancement bias` | [Watch Video](https://www.youtube.com/watch?v=trfUBIDeI1Y) | [Read Docs](https://arxiv.org/abs/2306.05685) | Build a calibrated LLM-judge with a strict 5-criteria rubric and swap presentation order to eliminate position bias. | `[ ]` ⚪ Not Started |
| 24 | Automated CI/CD Regression Testing for AI Pipelines | `GitHub Actions eval runner, assertion thresholds, tracking performance regressions across model versions` | [Watch Video](https://www.youtube.com/watch?v=B6Ovcc-IWsY) | [Read Docs](https://docs.smith.langchain.com/evaluation) | Create a GitHub Action that runs your evaluation suite on pull requests and blocks merges if faithfulness < 0.85. | `[ ]` ⚪ Not Started |

</details>

<details>
<summary><b>🔄 Phase 4: Function Calling & The Agent Loop (Lessons 25–29) (0/5 Completed)</b></summary>
<br>

| No. | Module Name | Key Concepts | Primary Video Link | Official Docs | Practice Task | Checkbox Status |
| :---: | :--- | :--- | :---: | :---: | :--- | :---: |
| 25 | The ReAct Paradigm (Reasoning + Acting) | `Thought-Action-Observation loop, trajectory logging, termination conditions, difference from pure generation` | [Watch Video](https://www.youtube.com/watch?v=Uimmj3EiXMI) | [Read Docs](https://arxiv.org/abs/2210.03629) | Implement a raw Python ReAct loop from scratch without frameworks using standard OpenAI API calls. | `[ ]` ⚪ Not Started |
| 26 | Function/Tool Schemas & Strict Argument Validation | `OpenAI tool definitions, parameter schemas, docstring parsing, Pydantic tool wrappers` | [Watch Video](https://www.youtube.com/watch?v=nQMLAO20QTg) | [Read Docs](https://developers.openai.com/api/docs/guides/function-calling) | Register 3 safe tools (calculator, weather, doc search) with strict Pydantic schemas and auto-generated descriptions. | `[ ]` ⚪ Not Started |
| 27 | Multi-Tool Execution & Parallel Function Calling | `Single-turn multiple tool calls, dependency graphs between tools, parallel async execution, result formatting` | [Watch Video](https://www.youtube.com/watch?v=JdlBsazAIOw) | [Read Docs](https://platform.openai.com/docs/guides/function-calling#parallel-function-calling) | Handle an LLM request that issues 3 parallel tool calls simultaneously, execute concurrently, and return combined results. | `[ ]` ⚪ Not Started |
| 28 | Error Handling, Self-Healing & Execution Sandboxing | `Tool exceptions fed back as observations, JSON decode error recovery, timeout safeguards, read-only DB permissions` | [Watch Video](https://www.youtube.com/watch?v=U5fyp_QSg2Q) | [Read Docs](https://huggingface.co/learn/agents-course/unit1/introduction) | Build a tool execution harness that catches tool exceptions and prompts the model to correct its arguments. | `[ ]` ⚪ Not Started |
| 29 | Idempotency, Side-Effects & Human Confirmation Gates | `Safe (GET) vs Destructive (POST/DELETE) tools, idempotency keys, duplicate execution guards, user approval interruption` | [Watch Video](https://www.youtube.com/watch?v=jGg_1h0qzaM) | [Read Docs](https://openai.github.io/openai-agents-python/) | Implement a draft-and-confirm gate: safe searches execute automatically; destructive actions pause for explicit approval. | `[ ]` ⚪ Not Started |

</details>

<details>
<summary><b>🕸️ Phase 5: Stateful Workflows with LangGraph (Lessons 30–36) (0/7 Completed)</b></summary>
<br>

| No. | Module Name | Key Concepts | Primary Video Link | Official Docs | Practice Task | Checkbox Status |
| :---: | :--- | :--- | :---: | :---: | :--- | :---: |
| 30 | LangGraph Architecture: State, Nodes & Edges | `StateGraph, agent state definition (TypedDict), START and END nodes, pure state transition functions` | [Watch Video](https://www.youtube.com/watch?v=jGg_1h0qzaM) | [Read Docs](https://academy.langchain.com/courses/intro-to-langgraph) | Build a 3-node sequential StateGraph that validates, enriches, and summarizes user inputs. | `[ ]` ⚪ Not Started |
| 31 | State Reducers & Message Handling | `Annotated[list, add_messages], mutating vs appending state, managing message histories, trimming context` | [Watch Video](https://www.youtube.com/watch?v=qMO49-pZfDg) | [Read Docs](https://docs.langchain.com/oss/python/langgraph/overview) | Implement a graph with custom reducer functions that track message counts and accumulate discovered entities. | `[ ]` ⚪ Not Started |
| 32 | Conditional Routing & Dynamic Branching | `add_conditional_edges, router functions, tool-call routing (tools_condition), looping vs terminating` | [Watch Video](https://www.youtube.com/watch?v=WwHzqmD7gjM) | [Read Docs](https://docs.langchain.com/oss/python/langgraph/) | Create a customer support triage graph that routes complaints to billing, technical support, or general FAQ. | `[ ]` ⚪ Not Started |
| 33 | Persistence & Checkpointing (MemorySaver & PostgreSQL) | `Thread IDs, checkpointer interface, persisting state across HTTP calls, session resumption` | [Watch Video](https://www.youtube.com/watch?v=YE6A5d8kNp4) | [Read Docs](https://docs.langchain.com/oss/python/langgraph/persistence) | Configure PostgresSaver to persist multi-turn conversational agent threads to a local database. | `[ ]` ⚪ Not Started |
| 34 | Human-in-the-Loop: interrupt() & State Resumption | `Halting execution before side-effects, state inspection, user approval inputs, updating state before resume` | [Watch Video](https://www.youtube.com/watch?v=6t7YJcEFUIY) | [Read Docs](https://docs.langchain.com/oss/python/langgraph/interrupts) | Build an agent that drafts a SQL query, halts for human inspection, and resumes only after receiving approval. | `[ ]` ⚪ Not Started |
| 35 | Time Travel & Dynamic State Replay | `Forking threads, historical checkpoints inspection, rolling back bad steps, debugging agent decisions` | [Watch Video](https://www.youtube.com/watch?v=OOZucZfh-QA) | [Read Docs](https://docs.langchain.com/oss/python/langgraph/) | Inspect checkpoint history, fork a previous state turn, and test an alternative tool call trajectory. | `[ ]` ⚪ Not Started |
| 36 | Phase 5 Capstone: Stateful Autonomous Research Assistant | `End-to-end LangGraph: Planning -> Searching -> Evaluating -> Citing -> Human Approval` | [Watch Video](https://www.youtube.com/watch?v=jGg_1h0qzaM) | [Read Docs](https://github.com/langchain-ai/langgraph) | Build and test a complete stateful research graph that plans research topics, searches tools, and produces reports. | `[ ]` ⚪ Not Started |

</details>

<details>
<summary><b>🤖 Phase 6: Multi-Agent Architectures & Autonomous Swarms (Lessons 37–42) (0/6 Completed)</b></summary>
<br>

| No. | Module Name | Key Concepts | Primary Video Link | Official Docs | Practice Task | Checkbox Status |
| :---: | :--- | :--- | :---: | :---: | :--- | :---: |
| 37 | Multi-Agent Topologies & Design Patterns | `Supervisor/Worker, Hierarchical networks, Peer-to-peer handoffs, Router patterns, when NOT to use multi-agent` | [Watch Video](https://www.youtube.com/watch?v=hvAPnpSfSGo) | [Read Docs](https://docs.langchain.com/oss/python/learn) | Map out architecture diagrams comparing single-agent vs multi-agent workflows for complex code generation. | `[ ]` ⚪ Not Started |
| 38 | Supervisor-Worker Architecture in LangGraph | `Central orchestrator, task delegation, specialist workers (Researcher, Coder, Reviewer), state aggregation` | [Watch Video](https://www.youtube.com/watch?v=B_0TNuYi56w) | [Read Docs](https://github.com/langchain-ai/langgraph/tree/main/examples/multi_agent) | Build a supervisor agent that assigns sub-tasks to a Data Analyst worker and a Writer worker, then merges output. | `[ ]` ⚪ Not Started |
| 39 | Handoffs & Swarm Patterns (OpenAI Agents SDK) | `Agent handoff functions, transferring conversation control, preserving conversation context, exit triggers` | [Watch Video](https://www.youtube.com/watch?v=fkwuGQrup6w) | [Read Docs](https://openai.github.io/openai-agents-python/) | Implement a triage desk that transfers customer inquiries between a Sales agent and a Technical Support agent. | `[ ]` ⚪ Not Started |
| 40 | Reflection, Self-Correction & Critique Loops | `Generator-Critic loops, automated rubric checking, revising drafts based on feedback, preventing oscillation` | [Watch Video](https://www.youtube.com/watch?v=gpf_sORacco) | [Read Docs](https://arxiv.org/abs/2303.11366) | Implement a coding agent paired with a test-runner critic that loops up to 3 times until all unit tests pass. | `[ ]` ⚪ Not Started |
| 41 | Safety Governors, Loop Detection & Token Budgets | `Infinite loop traps, tool repetition detection, step counters, wall-clock timeout caps, budget circuit breakers` | [Watch Video](https://www.youtube.com/watch?v=ruiLq0OzjkI) | [Read Docs](https://openai.github.io/openai-agents-python/guardrails/) | Build a budget governor middleware that terminates agent execution if steps > 10 or token spend exceeds $0.10. | `[ ]` ⚪ Not Started |
| 42 | Phase 6 Capstone: Multi-Agent Deep Research & Synthesis Team | `4-agent team (Planner, Web Researcher, Fact Checker, Technical Writer) with strict budget boundaries` | [Watch Video](https://www.youtube.com/watch?v=rV3HJ4LEZ7k) | [Read Docs](https://huggingface.co/learn/agents-course/en/unit0/introduction) | Deploy a multi-agent team that takes a prompt, decomposes it, conducts parallel searches, and synthesizes a verified whitepaper. | `[ ]` ⚪ Not Started |

</details>

<details>
<summary><b>🔌 Phase 7: Model Context Protocol (MCP) Ecosystem (Lessons 43–46) (0/4 Completed)</b></summary>
<br>

| No. | Module Name | Key Concepts | Primary Video Link | Official Docs | Practice Task | Checkbox Status |
| :---: | :--- | :--- | :---: | :---: | :--- | :---: |
| 43 | MCP Fundamentals: Architecture & Protocol Specifications | `Host, Client, and Server roles, JSON-RPC 2.0 message protocol, transport mechanisms (stdio vs SSE)` | [Watch Video](https://www.youtube.com/watch?v=CQywdSdi5iA) | [Read Docs](https://modelcontextprotocol.io/introduction) | Set up the official MCP Python SDK and inspect the JSON-RPC messages exchanged during tool discovery. | `[ ]` ⚪ Not Started |
| 44 | Building Custom Python MCP Servers (FastMCP) | `Exposing @mcp.tool(), @mcp.resource(), and @mcp.prompt(), schema reflection, stdio communication` | [Watch Video](https://www.youtube.com/watch?v=-8k9lGpGQ6g) | [Read Docs](https://modelcontextprotocol.io/docs/tutorials) | Create a custom MCP server that provides tools to query local markdown files and calculate math expressions. | `[ ]` ⚪ Not Started |
| 45 | MCP Resources, Prompts & Dynamic Context Injection | `Static vs dynamic resources, URI schemes (notes://), parameterized prompts, client subscription models` | [Watch Video](https://www.youtube.com/watch?v=tzrwxLNHtRY) | [Read Docs](https://modelcontextprotocol.io/specification/latest) | Build an MCP server that exposes database schemas as resources and provides standardized code-review prompt templates. | `[ ]` ⚪ Not Started |
| 46 | Integrating MCP Servers with LangGraph & Claude/OpenAI | `Client-side tool negotiation, wrapping MCP tools as LangChain tools, handling transport disconnects` | [Watch Video](https://www.youtube.com/watch?v=yesiY86juTM) | [Read Docs](https://github.com/modelcontextprotocol/python-sdk) | Connect your custom FastMCP server to a LangGraph agent loop and execute queries through the standard protocol. | `[ ]` ⚪ Not Started |

</details>

<details>
<summary><b>🚀 Phase 8: Production Engineering & System Scalability (Lessons 47–52) (0/6 Completed)</b></summary>
<br>

| No. | Module Name | Key Concepts | Primary Video Link | Official Docs | Practice Task | Checkbox Status |
| :---: | :--- | :--- | :---: | :---: | :--- | :---: |
| 47 | FastAPI Enterprise Architecture & Lifespan Management | `Clean architecture (routers, services, repos), application lifespan (@asynccontextmanager), health checks` | [Watch Video](https://www.youtube.com/watch?v=H9Blu0kWdZE) | [Read Docs](https://fastapi.tiangolo.com/advanced/events/) | Structure a production FastAPI application with configuration environments, lifespan hooks, and structured error responses. | `[ ]` ⚪ Not Started |
| 48 | Asynchronous PostgreSQL with SQLModel & Migrations | `Async engine, connection pool sizing, SQLModel schemas, Alembic database migrations, tenant data partitioning` | [Watch Video](https://www.youtube.com/watch?v=zTSmvUVbk8M) | [Read Docs](https://alembic.sqlalchemy.org/en/latest/) | Create an Alembic migration script for agent execution runs and run database schema upgrades. | `[ ]` ⚪ Not Started |
| 49 | Redis Caching, Rate Limiting & Ephemeral Locks | `Redis cache keys, semantic prompt caching, leaky bucket rate limiter, distributed locks (Redlock)` | [Watch Video](https://www.youtube.com/watch?v=jgpVdJB2sKQ) | [Read Docs](https://redis.io/docs/latest/) | Implement a Redis-backed rate limiter (10 req/min) and cache identical LLM query results for 1 hour. | `[ ]` ⚪ Not Started |
| 50 | Background Workers & Job Queues (Celery / ARQ / Redis) | `Decoupling HTTP requests from long agent tasks, task queue polling, job statuses (QUEUED, RUNNING, COMPLETED)` | [Watch Video](https://www.youtube.com/watch?v=jr088_AQMZ8) | [Read Docs](https://github.com/samuelcolvin/arq) | Build an async job queue endpoint: POST /jobs returns a job ID immediately; GET /jobs/{id} polls status. | `[ ]` ⚪ Not Started |
| 51 | Containerization with Docker & Multi-Stage Dockerfile | `Lightweight python-slim base images, multi-stage builds, non-root users, Docker Compose orchestration` | [Watch Video](https://www.youtube.com/watch?v=rjjES5IsPdg) | [Read Docs](https://docs.docker.com/get-started/) | Write an optimized multi-stage Dockerfile and a docker-compose.yml linking FastAPI, PostgreSQL, and Redis. | `[ ]` ⚪ Not Started |
| 52 | Production Observability: Structured Logging, Tracing & LangSmith | `Structured JSON logs (structlog), Request Correlation IDs, OpenTelemetry spans, LangSmith tracing` | [Watch Video](https://www.youtube.com/watch?v=nj1gK9wdpxo) | [Read Docs](https://docs.smith.langchain.com/) | Instrument your agent service with request IDs and stream execution traces to LangSmith / OpenTelemetry. | `[ ]` ⚪ Not Started |

</details>

<details>
<summary><b>🛡️ Phase 9: AI Security, Red Teaming & Responsible Autonomy (Lessons 53–56) (0/4 Completed)</b></summary>
<br>

| No. | Module Name | Key Concepts | Primary Video Link | Official Docs | Practice Task | Checkbox Status |
| :---: | :--- | :--- | :---: | :---: | :--- | :---: |
| 53 | OWASP Top 10 for LLMs & Threat Modeling | `Prompt injection (LLM01), Sensitive info disclosure (LLM06), Insecure plugin design (LLM07), Model theft` | [Watch Video](https://www.youtube.com/watch?v=d3aFLLMUWQs) | [Read Docs](https://genai.owasp.org/llm-top-10/) | Audit an agent system against the OWASP Top 10 checklist and document 3 high-priority vulnerabilities. | `[ ]` ⚪ Not Started |
| 54 | Direct & Indirect Prompt Injection Attacks & Defenses | `System prompt override, adversarial suffixes, indirect injection via malicious web/PDF content, canary tokens` | [Watch Video](https://www.youtube.com/watch?v=t2yNuFJnKnk) | [Read Docs](https://simonwillison.net/2023/May/2/prompt-injection-explained/) | Craft a benign-looking document containing hidden indirect injection and implement input delimiters to block it. | `[ ]` ⚪ Not Started |
| 55 | Tool Execution Security & Dockerized Sandboxing | `Arbitrary code execution risks, restricting system calls, running untrusted code in disposable Docker containers` | [Watch Video](https://www.youtube.com/watch?v=WQHCis4oDnA) | [Read Docs](https://github.com/e2b-dev/E2B) | Implement a secure Python code interpreter tool that executes code inside a restricted Docker container. | `[ ]` ⚪ Not Started |
| 56 | Guardrails, AWS Bedrock Guardrails, PII Redaction & Safety Policies | `AWS Bedrock Guardrails, Guardrails AI / NeMo, regex + NER PII redaction (Presidio), hallucination rails, prompt injection filters` | [Watch Video](https://www.youtube.com/watch?v=l7pKj3G1Kyw) | [Read Docs](https://aws.amazon.com/bedrock/guardrails/) | Set up Bedrock Guardrails / Presidio to automatically redact API keys, PII, and block malicious prompts. | `[ ]` ⚪ Not Started |

</details>

<details>
<summary><b>🏆 Phase 10: Capstone: Production Autonomous Research & Synthesis Agent (Lessons 57–60) (0/4 Completed)</b></summary>
<br>

| No. | Module Name | Key Concepts | Primary Video Link | Official Docs | Practice Task | Checkbox Status |
| :---: | :--- | :--- | :---: | :---: | :--- | :---: |
| 57 | Capstone Architecture: System Blueprint & Specifications | `End-to-end architecture (FastAPI backend + PostgreSQL job store + LangGraph coordinator + MCP tools)` | [Watch Video](https://www.youtube.com/watch?v=rV3HJ4LEZ7k) | [Read Docs](https://openai.github.io/openai-agents-python/) | Draft the complete architectural specification, database ER diagram, and state transition graph. | `[ ]` ⚪ Not Started |
| 58 | Core Orchestration Engine: Planner, Search & Synthesis | `Dynamic goal decomposition, parallel research execution, citation grounding, structured report generation` | [Watch Video](https://www.youtube.com/watch?v=jGg_1h0qzaM) | [Read Docs](https://docs.langchain.com/oss/python/langgraph/) | Implement the stateful LangGraph engine with custom MCP retrieval tools and citation generators. | `[ ]` ⚪ Not Started |
| 59 | Robust Backend API, Job Manager & Streaming UI | `Async job submission, status polling, live progress streaming over SSE, human approval endpoint` | [Watch Video](https://www.youtube.com/watch?v=0sOvCWFmrtA) | [Read Docs](https://fastapi.tiangolo.com/) | Expose REST endpoints /research/start, /research/{id}/status, /research/{id}/approve, and /research/{id}/report. | `[ ]` ⚪ Not Started |
| 60 | Automated Evals, Docker Deployment & Capstone Delivery | `End-to-end evaluation with Ragas, docker-compose deployment, automated test suite, documentation & demo` | [Watch Video](https://www.youtube.com/watch?v=7U1JTs3rl0w) | [Read Docs](https://docs.docker.com/compose/) | Run the complete test suite, benchmark faithfulness score (>0.85), spin up with docker-compose up, and publish! | `[ ]` ⚪ Not Started |

</details>

---

## 🚀 Top 5% Engineering Masterclass: Open-Source Models, VRAM Math & Fine-Tuning

Beyond standard cloud APIs, top-tier AI Engineers master on-premise open-source inference, hardware memory budgets, fine-tuning, and high-performance data processing:

| Topic & Masterclass Guide | Core Engineering Skills | Runnable Code & Resources |
| :--- | :--- | :---: |
| 🧮 **GPU VRAM & Quantization Calculator** | VRAM formula $(P \times B \times 1.2)$, KV Cache sizing, PagedAttention, AWQ vs GGUF | [`notes/vram_quantization_math.md`](./notes/vram_quantization_math.md) |
| 🧭 **Architecture Decision Matrix** | When to use Prompting vs RAG vs Fine-Tuning vs Classical ML (XGBoost) | [`notes/rag_vs_finetuning_decision_matrix.md`](./notes/rag_vs_finetuning_decision_matrix.md) |
| ⚡ **Local Inference with vLLM & Ollama** | Self-hosting Llama 3.1 & Qwen 2.5, OpenAI-compatible vLLM server, continuous batching | [`01-llm-engineering/local_inference_vllm_ollama.py`](./01-llm-engineering/local_inference_vllm_ollama.py) |
| 🎯 **Fine-Tuning (PEFT / LoRA / QLoRA)** | Low-Rank Adaptation math $(\Delta W = B \cdot A)$, Unsloth acceleration, QLoRA NF4 | [`01-llm-engineering/finetuning_lora_unsloth.py`](./01-llm-engineering/finetuning_lora_unsloth.py) |
| 🏎️ **High-Speed Data Ingestion (DuckDB & Polars)** | 50x faster analytical filtering over Parquet/JSONL before vector embedding generation | [`02-advanced-rag/fast_data_duckdb_polars.py`](./02-advanced-rag/fast_data_duckdb_polars.py) |
| ☁️ **Amazon Bedrock & Enterprise Security** | Serverless foundation models (Claude 3.5 Sonnet), Knowledge Bases, Bedrock Guardrails | [`notes/amazon_bedrock_guide.md`](./notes/amazon_bedrock_guide.md) |

---

## ⏱️ Suggested Weekly Routine (8–12 Hours / Week)

| Activity | Hours per Week | Focus |
| :--- | :---: | :--- |
| **Official Documentation** | 2 hrs | Read docs before tutorials; understand specs and schemas |
| **Videos / Course Lessons** | 2 hrs | Watch selected video lessons actively; clarify architectural concepts |
| **Hands-On Implementation** | 3–5 hrs | Build minimal implementations from scratch; test edge cases |
| **Debugging & Experiments** | 1 hr | Measure retrieval accuracy, test failure paths and cost limits |
| **Notes & Self-Explanation** | 1 hr | Record what failed, why, and explain the architecture without notes |

---

## 📜 The 8 Core AI Engineering Rules

1. **Don't copy-paste a framework demo and call it production.** Understand the raw HTTP and JSON-RPC mechanics first.
2. **Never move to multi-agent swarms before mastering a single-agent loop.** Delegation multiplies failure rates if single nodes fail.
3. **Don't trust an LLM output just because it is valid JSON.** Validate data semantics, types, and constraints strictly with Pydantic.
4. **Don't assume RAG works without quantitative retrieval and answer evaluation.** Measure Hit Rate, Faithfulness, and MRR.
5. **Never grant an agent unlimited steps, unchecked tools, or infinite token budgets.** Always enforce step counters, timeouts, and human approval gates.
6. **Tool execution must happen in application code, never in prompt faith.** The model proposes actions; the application controls and executes them.
7. **Maintain audit trails.** Record every prompt, retrieved chunk ID, tool call argument, and latency metric.
8. **Be able to draw and explain the state graph of every project from memory without looking at code.**

---

## 🎯 Your First Assignment

Before adopting LangGraph or multi-agent frameworks, answer these 5 questions in your notes:
1. *What is the fundamental difference between an LLM call, a tool call, a workflow, and an autonomous agent?*
2. *In a basic RAG system, which components are purely deterministic and which involve probabilistic model decisions?*
3. *Why should tool execution strictly happen in application code rather than allowing the model arbitrary access?*
4. *What happens if an agent enters an infinite loop calling the same tool repeatedly, and how do you terminate it gracefully?*
5. *What quantitative evidence would convince you that adding a reranker genuinely improved your RAG pipeline?*

Then implement a raw Python function-calling loop with **two safe tools** (e.g., calculator and local notes lookup) without using any external agent framework.

---

## 🚀 How to Sync Progress

Whenever you check off an item on your phone via [Issue #1](https://github.com/Rakmo5/ai-engineering/issues/1) or edit the local Excel file:
1. Double-click **`sync.bat`** (or run `python generate_readme.py && git push`).
2. Your local Excel sheet, README, and animated progress SVG will automatically synchronize in seconds!

*“Understand the mechanism first. Learn the framework second. Build the system third. Evaluate it fourth.”* 💻🤖🚀
