# Feature Specification: Retrieval-Grounded AI Agent with OpenRouter & Qdrant

**Feature Branch**: `001-rag-agent-openrouter`  
**Created**: 2025-12-24  
**Status**: Draft  
**Input**: User description: "**Build a retrieval-grounded AI agent using OpenAI Agents SDK with OpenRouter and Qdrant** ## Overview Build an AI agent that retrieves relevant book content from Qdrant and answers user questions **strictly using retrieved context**. The agent **MUST use the OpenAI Agents SDK**, but **LLM inference must be routed through OpenRouter**, not OpenAI directly. The agent must use an **OpenRouter API key only**, loaded from environment variables, and must follow the OpenRouter + OpenAI Agents SDK integration pattern shown in the reference example. This spec defines a **reusable, framework-agnostic agent core** suitable for CLI or script-based invocation and future wrapping by APIs or UIs. --- ## Target Audience - AI engineers building agent-based RAG systems - Developers using the OpenAI Agents SDK with non-OpenAI model providers - Teams building reusable agent cores decoupled from web frameworks --- ## Core Focus - Implementing an agent using the **OpenAI Agents SDK** - Routing model inference through **OpenRouter** - Using the OpenRouter-hosted model `mistralai/devstral-2512:free` - Retrieving semantically relevant content from **Qdrant** - Ensuring all responses are **fully grounded in retrieved book data** - Producing deterministic, inspectable retrieval and generation behavior --- ## Agent Framework (MANDATORY) - **Agent framework:** OpenAI Agents SDK - Required components: - `Agent` - `Runner` - `RunConfig` - `OpenAIChatCompletionsModel` - `AsyncOpenAI` ❌ Do NOT use any alternative agent framework ❌ Do NOT bypass the OpenAI Agents SDK --- ## Model & Provider Requirements (STRICT) - **LLM Provider:** OpenRouter - **Model (MANDATORY):** `mistralai/devstral-2512:free` - **Client Configuration:** - Use `AsyncOpenAI` with: - `base_url = "https://openrouter.ai/api/v1"` - `api_key` loaded from environment variables - **API Key Rules:** - Use **ONLY** `OPENROUTER_API_KEY` - Load from `.env` or environment variables - Do NOT use `OPENAI_API_KEY` - Do NOT hardcode any API keys - Do NOT use any other provider’s API key The OpenAI Agents SDK must be configured exactly to work with OpenRouter in the same pattern as the provided example. --- ## Retrieval Requirements - **Vector Database:** Qdrant Cloud - **Collection:** Existing collection created in Spec-1 - **Embeddings:** - Use the **same Cohere embedding model** used during ingestion - Embedding behavior must be deterministic and inspectable --- ## Agent Responsibilities The agent must: 1. Accept a natural-language user query 2. Generate an embedding for the query 3. Perform semantic similarity search against Qdrant 4. Retrieve the most relevant book content chunks 5. Inject retrieved content into the agent’s prompt or context 6. Generate answers using **ONLY** retrieved content 7. Avoid hallucinations and external knowledge 8. Gracefully handle cases where no relevant context is found --- ## Invocation Requirements - Agent must be invokable programmatically via: - CLI execution - Python script execution using `Runner.run_sync` or equivalent --- ## Constraints - **OpenAI Agents SDK is REQUIRED** - **OpenRouter is REQUIRED** - **Only `OPENROUTER_API_KEY` may be used** - **No OpenAI-hosted models** - **No web servers or API frameworks** - **No FastAPI, Flask, or HTTP endpoints** - **No streaming responses** - **No authentication or session management** - **No fine-tuning** - **No long-term memory or persistence** - **No external tools beyond retrieval and generation** - **Deterministic, inspectable retrieval behavior** --- ## Explicitly Not Building - Frontend or UI - REST or GraphQL APIs - User authentication or authorization - Tool calling beyond Qdrant retrieval - Vector ingestion pipelines (already completed in Spec-1) --- ## Success Criteria The implementation is successful when: - The agent is built using the **OpenAI Agents SDK** - The model is **`mistralai/devstral-2512:free` via OpenRouter** - The OpenRouter API key is loaded from environment variables - No OpenAI API key is used anywhere - Qdrant retrieval functions correctly - All answers are grounded strictly in retrieved book content - The agent behaves deterministically and predictably - The agent core can be reused in downstream systems"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Answer Query with Retrieved Content (Priority: P1)

As a user, I want to ask the AI agent a natural language query, so that I can receive an answer strictly grounded in relevant book content retrieved from Qdrant.

**Why this priority**: This is the core functionality of the RAG agent, demonstrating its ability to retrieve and synthesize information from a defined knowledge base.

**Independent Test**: The agent can be invoked with a specific query via CLI or script, and its response can be manually inspected to confirm it uses only retrieved content.

**Acceptance Scenarios**:

1. **Given** a natural-language query (e.g., "What is ROS 2?"), **When** the agent processes the query, **Then** it generates an embedding for the query.
2. **Given** the query embedding, **When** the agent performs a semantic search against Qdrant, **Then** it retrieves the most relevant book content chunks.
3. **Given** the retrieved content chunks, **When** the agent generates an answer, **Then** the answer is based **ONLY** on the provided content.
4. **Given** a query, **When** the agent generates an answer, **Then** the answer avoids hallucinations and external knowledge.
5. **Given** a query for which no relevant context is found in Qdrant, **When** the agent processes the query, **Then** it gracefully handles the lack of context (e.g., by stating it cannot find relevant information).

---

### User Story 2 - Metadata Integrity Verification (Priority: P2)

As an AI engineer, I want to ensure the retrieval process is deterministic and inspectable, so that I can verify the integrity of the RAG pipeline.

**Why this priority**: Determinism and inspectability are crucial for debugging, reproducibility, and ensuring the reliability of the RAG system.

**Independent Test**: The retrieval process can be triggered with the same query multiple times, and the sequence of retrieved chunks and their metadata should be identical.

**Acceptance Scenarios**:

1. **Given** the same natural-language query, **When** the agent retrieves content from Qdrant multiple times, **Then** the same content chunks are retrieved in the same order.
2. **Given** the retrieval of content chunks, **When** the internal workings are observed (e.g., logging), **Then** the embedding generation and Qdrant search behavior are inspectable.

---

### Edge Cases

- What happens when the Cohere API key or OpenRouter API key is missing or invalid? The agent should fail gracefully and report an authentication error.
- How does the system handle queries with no relevant results in Qdrant? It should indicate that it cannot provide an answer based on the available knowledge.
- What happens if Qdrant is unreachable? The agent should report a connection error.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The agent MUST accept a natural-language user query as input.
- **FR-002**: The agent MUST generate an embedding for the user query using the Cohere embedding model used during ingestion.
- **FR-003**: The agent MUST perform a semantic similarity search against the existing Qdrant Cloud collection.
- **FR-004**: The agent MUST retrieve the most relevant book content chunks based on the search.
- **FR-005**: The agent MUST inject the retrieved content into its prompt or context for answer generation.
- **FR-006**: The agent MUST generate answers using **ONLY** the retrieved content.
- **FR-007**: The agent MUST avoid introducing external knowledge or hallucinating information.
- **FR-008**: The agent MUST gracefully handle scenarios where no relevant context is found in Qdrant.
- **FR-009**: The agent MUST be built using the **OpenAI Agents SDK**.
- **FR-010**: The agent's LLM inference MUST be routed through **OpenRouter**.
- **FR-011**: The agent MUST use the OpenRouter-hosted model `mistralai/devstral-2512:free`.
- **FR-012**: The agent MUST configure `AsyncOpenAI` with `base_url = "https://openrouter.ai/api/v1"` and an API key.
- **FR-013**: The agent MUST load the `OPENROUTER_API_KEY` from environment variables (e.g., `.env`).
- **FR-014**: The agent MUST NOT use any other API keys (e.g., `OPENAI_API_KEY`).
- **FR-015**: The agent MUST be invokable programmatically via CLI execution or Python script execution (`Runner.run_sync`).
- **FR-016**: The agent MUST ensure embedding behavior is deterministic and inspectable.

### Out of Scope

- No LLM-based response generation or synthesis.
- No advanced re-ranking or hybrid search methods.
- No API endpoints or web server integration (e.g., FastAPI).
- No frontend UI components.
- This feature is read-only; it will not modify, delete, or re-ingest any data in the vector database.
- No OpenAI-hosted models
- No web servers or API frameworks
- No FastAPI, Flask, or HTTP endpoints
- No streaming responses
- No authentication or session management
- No fine-tuning
- No long-term memory or persistence
- No external tools beyond retrieval and generation
- No frontend or UI
- No REST or GraphQL APIs
- No user authentication or authorization
- No tool calling beyond Qdrant retrieval
- No vector ingestion pipelines (already completed in Spec-1)

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: When tested with 10 distinct queries, 8 out of 10 answers MUST be strictly grounded in the retrieved book content upon manual inspection.
- **SC-002**: The agent MUST successfully load the `OPENROUTER_API_KEY` from environment variables without hardcoding.
- **SC-003**: The agent MUST successfully connect to Qdrant Cloud and retrieve content.
- **SC-004**: For a given query, the Qdrant retrieval process MUST consistently return the same set of relevant content chunks and scores.
- **SC-005**: The agent MUST correctly identify and indicate when no relevant context is found for a query.
- **SC-006**: The agent core can be reused in downstream systems.
