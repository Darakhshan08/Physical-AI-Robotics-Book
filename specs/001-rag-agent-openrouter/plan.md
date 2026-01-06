# Implementation Plan: Retrieval-Grounded AI Agent with OpenRouter & Qdrant

**Branch**: `001-rag-agent-openrouter` | **Date**: 2025-12-24 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `specs/001-rag-agent-openrouter/spec.md`

## Summary

This plan outlines the implementation of a retrieval-grounded AI agent using the OpenAI Agents SDK, with LLM inference routed through OpenRouter, and content retrieval from Qdrant. The agent will answer user questions strictly based on retrieved book content, ensuring no hallucinations and deterministic behavior.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: `openai` (for Agents SDK), `cohere`, `qdrant-client`, `python-dotenv`
**LLM Provider**: OpenRouter
**Model**: `mistralai/devstral-2512:free`
**Vector Database**: Qdrant Cloud (existing collection)
**Embeddings**: Cohere `embed-english-v3.0` (same as ingestion)
**Agent Framework**: OpenAI Agents SDK (`Agent`, `Runner`, `RunConfig`, `OpenAIChatCompletionsModel`, `AsyncOpenAI`)
**Target Platform**: Local execution via CLI or Python script.
**Project Type**: A reusable, framework-agnostic agent core.

## Constitution Check

*GATE: Must pass before Phase 0 research.*

-   **[PASS] Tech Stack**: Aligns with Python 3.11+, OpenAI Agents SDK (via OpenRouter), Cohere, Qdrant Cloud.
-   **[PASS] Core Principles**: The agent's core responsibility is grounded responses, avoiding hallucinations, aligning with the "Answers grounded in book content only" and "No hallucinations" principles from the RAG Chatbot Backend constitution.
-   **[PASS] RAG Pipeline**: Uses Cohere for embeddings and Qdrant for vector search, consistent with the RAG pipeline definition.
-   **[PASS] Constraints**: Adheres to using `.env` for secrets, OpenRouter API key only, and no web servers.

No violations detected.

## Project Structure

The agent core will reside in the `backend/` directory, potentially creating new files like `backend/rag_agent.py` and `backend/retriever.py` if not already present.

### Documentation (this feature)

```text
specs/001-rag-agent-openrouter/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
└── tasks.md             # Phase 2 output (created by /sp.tasks)
```

### Source Code (repository root - example)

```text
backend/
├── .env
├── main.py
├── pyproject.toml
├── README.md
├── retrieve.py          # Existing script for retrieval validation
└── rag_agent.py         # NEW: Core agent implementation
```

**Structure Decision**: A new file, `rag_agent.py`, will be added to the `backend/` directory to house the core agent logic. Existing retrieval logic might be adapted or leveraged from `retrieve.py`.

## Complexity Tracking

No constitutional violations were found that require justification. This feature introduces a new agent framework integration (OpenAI Agents SDK with OpenRouter) and ties together existing components (Qdrant retrieval, Cohere embeddings). The complexity is managed by breaking it down into distinct phases.

---

## Phase 1: Environment & Configuration Setup
1. Verify the project uses a Python environment compatible with the OpenAI Agents SDK.
2. Ensure the following environment variables are defined (e.g., in `.env`):
   - `OPENROUTER_API_KEY`
   - `QDRANT_URL`
   - `QDRANT_API_KEY`
   - `QDRANT_COLLECTION_NAME`
   - Cohere embedding configuration variables used in Spec-1.
3. Add runtime validation to fail fast if `OPENROUTER_API_KEY` is missing.
4. Confirm no `OPENAI_API_KEY` is referenced or required anywhere in the codebase.

---

## Phase 2: OpenRouter + OpenAI Agents SDK Integration
1. Initialize an `AsyncOpenAI` client using:
   - `base_url = "https://openrouter.ai/api/v1"`
   - `api_key = OPENROUTER_API_KEY`
2. Configure `OpenAIChatCompletionsModel` with:
   - Model: `mistralai/devstral-2512:free`
   - The external OpenRouter-backed client
3. Create a `RunConfig`:
   - Attach the model
   - Set `model_provider` to the OpenRouter client
   - Disable tracing for deterministic behavior
4. Validate that a minimal agent invocation works (non-RAG sanity check).

---

## Phase 3: Embedding & Retrieval Layer
1. Implement query embedding using the **same Cohere embedding model** used during ingestion.
2. Connect to Qdrant Cloud using environment-based configuration.
3. Implement semantic similarity search:
   - Input: query embedding
   - Output: top-k relevant chunks with metadata
4. Ensure retrieval behavior is deterministic:
   - Fixed `top_k`
   - Stable similarity metric
5. Add explicit handling for empty or low-confidence retrieval results.

---

## Phase 4: Context Construction & Grounding
1. Normalize retrieved chunks into a clean context block.
2. Enforce strict grounding rules:
   - Retrieved text is the **only** source of truth.
   - No external or prior knowledge allowed.
3. Define agent instructions that:
   - Explicitly forbid hallucination
   - Require citing or paraphrasing only retrieved content
4. Inject retrieved context into the agent prompt before execution.

---

## Phase 5: Agent Definition
1. Create an `Agent` instance using the OpenAI Agents SDK.
2. Define system-level instructions:
   - Role: Retrieval-grounded book assistant
   - Constraint: Answer only using provided context
3. Keep agent state stateless and reusable.
4. Ensure no tool usage beyond retrieval is introduced.

---

## Phase 6: Execution Flow
1. Accept a natural-language user query.
2. Generate query embedding.
3. Retrieve relevant chunks from Qdrant.
4. If no context is found:
   - Return a graceful “answer not available in the data” response.
5. If context is found:
   - Run the agent using `Runner.run_sync` with `RunConfig`.
6. Return the final grounded response.

---

## Phase 7: Error Handling & Validation
1. Validate required environment variables at startup.
2. Handle:
   - Qdrant connection failures
   - Empty retrieval results
   - Model invocation errors
3. Surface clear, actionable error messages.
4. Ensure failures do not fall back to unguided generation.

---

## Phase 8: Determinism & Inspectability
1. Log:
   - Retrieved chunk IDs
   - Similarity scores
   - Context passed to the agent
2. Ensure identical inputs produce identical outputs (within model limits).
3. Avoid randomness where configurable.

---

## Phase 9: Programmatic Invocation
1. Provide a clean entry point:
   - CLI invocation OR
   - Script-based function call
2. Ensure no web framework or HTTP layer is introduced.
3. Document usage clearly for downstream integrators.

---

## Phase 10: Final Verification
1. Confirm the OpenAI Agents SDK is used end-to-end.
2. Confirm OpenRouter is the only model provider.
3. Confirm `mistralai/devstral-2512:free` is used.
4. Confirm all answers are strictly grounded in Qdrant data.
5. Confirm no OpenAI API key or model is referenced anywhere.

---

## Deliverables
- Retrieval-grounded agent core
- OpenRouter-backed model configuration
- Qdrant retrieval integration
- CLI or script-based invocation path
- Deterministic, inspectable execution flow