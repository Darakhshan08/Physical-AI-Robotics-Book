---
description: "Task list for Retrieval-Grounded AI Agent with OpenRouter & Qdrant"
---

# Tasks: Retrieval-Grounded AI Agent with OpenRouter & Qdrant

**Input**: Design documents from `/specs/001-rag-agent-openrouter/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2)
- Include exact file paths in descriptions

## Path Conventions

- The core agent will reside in `backend/rag_agent.py`.
- Helper functions might be in `backend/utils.py` or integrated into `backend/rag_agent.py`.

## Phase 1: Environment & Configuration Setup

**Purpose**: Prepare the project environment and configuration for agent development.

- [C] T001 Verify the project uses a Python environment compatible with the OpenAI Agents SDK.
- [C] T002 Add runtime validation to fail fast if `OPENROUTER_API_KEY` is missing in `backend/rag_agent.py`.
- [C] T003 Confirm no `OPENAI_API_KEY` is referenced or required anywhere in the codebase by checking `backend/`.
- [C] T004 Ensure `OPENROUTER_API_KEY`, `QDRANT_URL`, `QDRANT_API_KEY`, `QDRANT_COLLECTION_NAME` and Cohere embedding configuration variables are defined (e.g., in `.env` or equivalent configuration management).

---

## Phase 2: User Story 1 - Answer Query with Retrieved Content (Priority: P1) 🎯 MVP

**Goal**: Implement the core agent functionality to answer a natural language query strictly grounded in retrieved book content.

**Independent Test**: Invoke the agent via CLI or script with a specific query, and manually inspect its response to confirm it uses only retrieved content from Qdrant.

### Implementation for User Story 1

- [C] T005 [US1] Create the file `backend/rag_agent.py`.
- [C] T006 [US1] In `backend/rag_agent.py`, implement environment variable loading and validation.
- [C] T007 [US1] In `backend/rag_agent.py`, initialize an `AsyncOpenAI` client with `base_url = "https://openrouter.ai/api/v1"` and `api_key = OPENROUTER_API_KEY`.
- [C] T008 [US1] In `backend/rag_agent.py`, configure `OpenAIChatCompletionsModel` with `mistralai/devstral-2512:free` and the OpenRouter-backed client.
- [C] T009 [US1] In `backend/rag_agent.py`, create a `RunConfig` attaching the model and setting `model_provider` to the OpenRouter client, disabling tracing.
- [C] T010 [US1] In `backend/rag_agent.py`, implement query embedding using the same Cohere embedding model used during ingestion (FR-002).
- [C] T011 [US1] In `backend/rag_agent.py`, implement connection to Qdrant Cloud using environment-based configuration.
- [C] T012 [US1] In `backend/rag_agent.py`, implement semantic similarity search against the Qdrant `rag_embedding` collection to retrieve top-k relevant chunks (FR-003, FR-004).
- [C] T013 [US1] In `backend/rag_agent.py`, normalize retrieved chunks into a clean context block.
- [C] T014 [US1] In `backend/rag_agent.py`, define system-level agent instructions to enforce strict grounding rules (only retrieved content, no hallucination, citing source if possible).
- [C] T015 [US1] In `backend/rag_agent.py`, inject retrieved context into the agent's prompt before execution (FR-005).
- [C] T016 [US1] In `backend/rag_agent.py`, create an `Agent` instance using the OpenAI Agents SDK (FR-009).
- [C] T017 [US1] In `backend/rag_agent.py`, implement the main execution flow to accept a user query, perform retrieval, and run the agent using `Runner.run_sync` (FR-001, FR-015).
- [C] T018 [US1] In `backend/rag_agent.py`, ensure the agent generates answers using **ONLY** retrieved content (FR-006, FR-007).
- [C] T019 [US1] In `backend/rag_agent.py`, add handling for cases where no relevant context is found, returning a graceful "answer not available" response (FR-008).

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently via CLI/script.

---

## Phase 3: User Story 2 - Metadata Integrity Verification (Priority: P2)

**Goal**: Ensure the retrieval process is deterministic and inspectable for debugging and reproducibility.

**Independent Test**: Run the agent with the same query multiple times and verify that the retrieved chunks and their metadata (from logs) are identical.

### Implementation for User Story 2

- [C] T020 [US2] In `backend/rag_agent.py`, ensure retrieval behavior is deterministic (fixed `top_k`, stable similarity metric).
- [C] T021 [US2] In `backend/rag_agent.py`, add logging for retrieved chunk IDs, similarity scores, and the context passed to the agent (FR-016).
- [C] T022 [US2] In `backend/rag_agent.py`, implement error handling for Qdrant connection failures and model invocation errors.
- [C] T023 [US2] In `backend/rag_agent.py`, ensure identical inputs produce identical outputs (within model limits) by avoiding randomness where configurable.

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently. The agent's retrieval is deterministic and its process inspectable.

---

## Phase 4: Polish & Cross-Cutting Concerns

**Purpose**: Refinement, error handling, and final verification.

- [C] T024 In `backend/rag_agent.py`, add comprehensive docstrings and type hints to all functions and methods.
- [C] T025 Review and refine prompt engineering for the agent's system instructions to maximize grounding and minimize hallucination.
- [C] T026 Final verification: Confirm OpenAI Agents SDK, OpenRouter model (`mistralai/devstral-2512:free`), and Qdrant are used as specified (Phase 10 from `plan.md`).
- [C] T027 Final verification: Confirm no OpenAI API key or model is referenced anywhere in `backend/rag_agent.py`.
- [C] T028 Document usage clearly for downstream integrators in `backend/README.md` or a new `backend/docs/agent_usage.md`.

---

## Final Implementation Task: Fully Compliant RAG Agent

- [X] T001 Implement the retrieval-grounded AI agent in `backend/rag_agent.py` strictly according to the new specification, using **direct imports from `agents` for official OpenAI Agents SDK components** (Agent, Runner, RunConfig, OpenAIChatCompletionsModel), routing all LLM calls through OpenRouter, correcting Qdrant `search` API usage, implementing Cohere embeddings, and ensuring all architectural and quality requirements are met.
