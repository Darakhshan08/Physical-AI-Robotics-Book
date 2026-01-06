---
id: 2
title: Create RAG agent with OpenRouter and Qdrant plan
stage: plan
date: 2025-12-25
surface: agent
model: gemini-pro
feature: 001-rag-agent-openrouter
branch: 001-rag-agent-openrouter
user: user
command: None
labels: []
links:
  spec: specs/001-rag-agent-openrouter/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-rag-agent-openrouter/plan.md
  - GEMINI.md
tests:
  - none
---

## Prompt

**Implementation Plan for Retrieval-Grounded Agent Using OpenAI Agents SDK with OpenRouter + Qdrant**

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

## Response snapshot

Created a new implementation plan at `specs/001-rag-agent-openrouter/plan.md` based on the provided detailed plan, incorporating information from the feature specification (`specs/001-rag-agent-openrouter/spec.md`) and the project constitution (`.specify/memory/constitution.md`). The Gemini agent context (`GEMINI.md`) was also updated with the new feature's technical details.

## Outcome

- ✅ Impact: A detailed implementation plan has been generated, providing a roadmap for developing the RAG agent with OpenRouter and Qdrant.
- 🧪 Tests: None
- 📁 Files: 
  - specs/001-rag-agent-openrouter/plan.md
  - GEMINI.md
- 🔁 Next prompts: The next step is to run `/sp.tasks` to generate actionable tasks based on this plan.
- 🧠 Reflection: The plan successfully integrates the specific requirements for OpenRouter, OpenAI Agents SDK, and Qdrant into a structured implementation approach, aligning with the project's constitutional principles.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): None
- Next experiment (smallest change to try): None
