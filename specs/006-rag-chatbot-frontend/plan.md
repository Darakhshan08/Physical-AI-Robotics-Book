# Implementation Plan: RAG Chatbot Frontend Integration

**Branch**: `006-rag-chatbot-frontend` | **Date**: 2025-12-29 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/006-rag-chatbot-frontend/spec.md`

**Note**: This template is filled in by the `/sp.plan` command.

## Summary

This plan outlines the technical approach for integrating the existing RAG agent with a frontend chatbot. A new FastAPI backend will be created to expose the agent's functionality. The Docusaurus frontend will be updated with a floating, site-wide React component to serve as the chat interface. This interface will support both global book queries and queries based on user-selected text.

## Technical Context

**Language/Version**: Python 3.11+ (Backend), JavaScript/React (Frontend)
**Primary Dependencies**: FastAPI, Uvicorn (Backend); React, Docusaurus (Frontend)
**Storage**: N/A (State is ephemeral for the chat session)
**Testing**: Pytest (Backend), Jest/React Testing Library (Frontend)
**Target Platform**: Local development environment (Linux/WSL, Windows, macOS)
**Project Type**: Web application (Backend/Frontend structure)
**Performance Goals**: < 5-second end-to-end response time for p90 queries.
**Constraints**: The existing RAG agent logic (`backend/rag_agent.py`) must not be modified.
**Scale/Scope**: Single-user local development.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Clarity**: The plan is clear and follows established patterns. (PASS)
- **Accuracy**: The technical approach is based on standard practices for the chosen frameworks. (PASS)
- **Consistency**: The plan maintains the project's frontend (Docusaurus) and backend (FastAPI) structure. (PASS)
- **Deployability**: All proposed changes are compatible with local development servers and do not inhibit the existing deployment process. (PASS)
- **Grounding**: The plan ensures the chatbot's answers remain grounded in the provided context. (PASS)

All constitution checks pass.

## Project Structure

### Documentation (this feature)

```text
specs/006-rag-chatbot-frontend/
├── plan.md              # This file
├── research.md          # Research on Docusaurus components and text selection
├── data-model.md        # Defines frontend data structures (Message, Conversation)
├── quickstart.md        # Guide to running the feature locally
├── contracts/           # API contract for the /chat endpoint
│   └── openapi.yml
└── tasks.md             # To be created by /sp.tasks
```

### Source Code (repository root)

```text
backend/
├── main.py              # New: FastAPI application entry point
└── rag_agent.py         # Existing: RAG agent logic to be imported

frontend/ (existing 'src' directory)
└── src/
    ├── theme/
    │   └── Layout/      # New: Swizzled component to host the chatbot
    │       └── index.js
    ├── components/
    │   ├── Chatbot/     # New: Main chatbot component directory
    │   │   ├── index.js
    │   │   ├── ChatWindow.js
    │   │   └── styles.css
    │   └── SelectionMenu/ # New: Component for the "Ask about selection" button
    └── hooks/
        └── useTextSelection.js # New: Hook to detect text selection
```

**Structure Decision**: The project already has a `backend` directory and a Docusaurus `src` directory (which acts as the `frontend`). New components will be added to these existing structures. The FastAPI app will be created in `backend/main.py`, and all new React components will be added under `src/components`, `src/theme`, and `src/hooks`.

## Complexity Tracking

No violations of the constitution were identified. This section is not required.