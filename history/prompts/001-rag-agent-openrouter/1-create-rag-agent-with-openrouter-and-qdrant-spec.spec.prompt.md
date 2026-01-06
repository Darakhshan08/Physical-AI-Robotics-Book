---
id: 1
title: Create RAG agent with OpenRouter and Qdrant spec
stage: spec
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
  - specs/001-rag-agent-openrouter/spec.md
  - specs/001-rag-agent-openrouter/checklists/requirements.md
tests:
  - none
---

## Prompt

**Build a retrieval-grounded AI agent using OpenAI Agents SDK with OpenRouter and Qdrant** ## Overview Build an AI agent that retrieves relevant book content from Qdrant and answers user questions **strictly using retrieved context**. The agent **MUST use the OpenAI Agents SDK**, but **LLM inference must be routed through OpenRouter**, not OpenAI directly. The agent must use an **OpenRouter API key only**, loaded from environment variables, and must follow the OpenRouter + OpenAI Agents SDK integration pattern shown in the reference example. This spec defines a **reusable, framework-agnostic agent core** suitable for CLI or script-based invocation and future wrapping by APIs or UIs. --- ## Target Audience - AI engineers building agent-based RAG systems - Developers using the OpenAI Agents SDK with non-OpenAI model providers - Teams building reusable agent cores decoupled from web frameworks --- ## Core Focus - Implementing an agent using the **OpenAI Agents SDK** - Routing model inference through **OpenRouter** - Using the OpenRouter-hosted model `mistralai/devstral-2512:free` - Retrieving semantically relevant content from **Qdrant** - Ensuring all responses are **fully grounded in retrieved book data** - Producing deterministic, inspectable retrieval and generation behavior --- ## Agent Framework (MANDATORY) - **Agent framework:** OpenAI Agents SDK - Required components: - `Agent` - `Runner` - `RunConfig` - `OpenAIChatCompletionsModel` - `AsyncOpenAI` ❌ Do NOT use any alternative agent framework ❌ Do NOT bypass the OpenAI Agents SDK --- ## Model & Provider Requirements (STRICT) - **LLM Provider:** OpenRouter - **Model (MANDATORY):** `mistralai/devstral-2512:free` - **Client Configuration:** - Use `AsyncOpenAI` with: - `base_url = "https://openrouter.ai/api/v1"` - `api_key` loaded from environment variables - **API Key Rules:** - Use **ONLY** `OPENROUTER_API_KEY` - Load from `.env` or environment variables - Do NOT use `OPENAI_API_KEY` - Do NOT hardcode any API keys - Do NOT use any other provider’s API key The OpenAI Agents SDK must be configured exactly to work with OpenRouter in the same pattern as the provided example. --- ## Retrieval Requirements - **Vector Database:** Qdrant Cloud - **Collection:** Existing collection created in Spec-1 - **Embeddings:** - Use the **same Cohere embedding model** used during ingestion - Embedding behavior must be deterministic and inspectable --- ## Agent Responsibilities The agent must: 1. Accept a natural-language user query 2. Generate an embedding for the query 3. Perform semantic similarity search against Qdrant 4. Retrieve the most relevant book content chunks 5. Inject retrieved content into the agent’s prompt or context 6. Generate answers using **ONLY** retrieved content 7. Avoid hallucinations and external knowledge 8. Gracefully handle cases where no relevant context is found --- ## Invocation Requirements - Agent must be invokable programmatically via: - CLI execution - Python script execution using `Runner.run_sync` or equivalent --- ## Constraints - **OpenAI Agents SDK is REQUIRED** - **OpenRouter is REQUIRED** - **Only `OPENROUTER_API_KEY` may be used** - **No OpenAI-hosted models** - **No web servers or API frameworks** - **No FastAPI, Flask, or HTTP endpoints** - **No streaming responses** - **No authentication or session management** - **No fine-tuning** - **No long-term memory or persistence** - **No external tools beyond retrieval and generation** - **Deterministic, inspectable retrieval behavior** --- ## Explicitly Not Building - Frontend or UI - REST or GraphQL APIs - User authentication or authorization - Tool calling beyond Qdrant retrieval - Vector ingestion pipelines (already completed in Spec-1) --- ## Success Criteria The implementation is successful when: - The agent is built using the **OpenAI Agents SDK** - The model is **`mistralai/devstral-2512:free` via OpenRouter** - The OpenRouter API key is loaded from environment variables - No OpenAI API key is used anywhere - Qdrant retrieval functions correctly - All answers are grounded strictly in retrieved book content - The agent behaves deterministically and predictably - The agent core can be reused in downstream systems

## Response snapshot

Created a new feature branch `001-rag-agent-openrouter` and populated `specs/001-rag-agent-openrouter/spec.md` with the detailed feature specification for building a retrieval-grounded AI agent using OpenAI Agents SDK with OpenRouter and Qdrant. Also created the corresponding quality checklist at `specs/001-rag-agent-openrouter/checklists/requirements.md` and marked all items as complete.

## Outcome

- ✅ Impact: A comprehensive feature specification has been created, outlining user scenarios, functional requirements, and success criteria for the RAG agent.
- 🧪 Tests: None
- 📁 Files: 
  - specs/001-rag-agent-openrouter/spec.md
  - specs/001-rag-agent-openrouter/checklists/requirements.md
- 🔁 Next prompts: The next step is to run `/sp.plan` to create an implementation plan based on this specification.
- 🧠 Reflection: Faced issues with `create-new-feature.ps1` due to PowerShell argument parsing, requiring manual creation of branch and spec file content. This highlights a limitation in automated script execution with very long string arguments.

## Evaluation notes (flywheel)

- Failure modes observed: Persistent PowerShell argument parsing issues with `create-new-feature.ps1` for long feature descriptions.
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): None
- Next experiment (smallest change to try): Investigate robust ways to pass long string arguments to PowerShell scripts, possibly by writing to a temporary file and reading from there within the script.
