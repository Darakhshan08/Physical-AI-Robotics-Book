# Feature Specification: RAG Chatbot Frontend Integration

**Feature Branch**: `006-rag-chatbot-frontend`
**Created**: 2025-12-29
**Status**: Draft
**Input**: User description: "Integrate the RAG agent with an attractive frontend chatbot using FastAPI to enable end-to-end question answering over book content, including answering questions based only on user-selected text..."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Global Book Question (Priority: P1)

A user visiting the digital book website wants to ask a general question about the content. They click on a floating chatbot icon, which opens a chat interface. They type their question and receive an answer generated from the entire book's content.

**Why this priority**: This provides the core value of having a RAG agent for the book, allowing users to quickly find information without manual searching.

**Independent Test**: Can be tested by accessing the website, opening the chatbot, and asking a question. The delivery of a relevant answer confirms the value.

**Acceptance Scenarios**:

1.  **Given** the user is on any page of the book website, **When** they click the floating chatbot icon, **Then** the chat interface becomes visible.
2.  **Given** the chat interface is open, **When** the user types a question and submits it, **Then** a response from the agent is displayed.
3.  **Given** the user has asked a question, **When** the agent provides an answer, **Then** the answer is relevant to the book's content.

---

### User Story 2 - Selected Text Question (Priority: P2)

A user is reading a specific section of the book and is confused by a paragraph. They highlight the text, and a context menu or button appears to "Ask about selection". They click it, the chatbot interface opens with the selected text as context, and they can ask a clarifying question. The agent's answer is based *only* on the selected text.

**Why this priority**: This enhances the reading experience by allowing for highly contextual, in-place clarification, which is a powerful learning tool.

**Independent Test**: Can be tested by selecting text on a page, triggering the context-aware query, and verifying the agent's response is constrained to that context.

**Acceptance Scenarios**:

1.  **Given** a user has selected a block of text on a page, **When** they invoke the "ask about selection" action, **Then** the chatbot interface opens.
2.  **Given** the user asks a question about the selected text, **When** the agent responds, **Then** the answer is generated exclusively from the content of the selected text.
3.  **Given** the user asks a question whose answer is not in the selected text, **When** the agent responds, **Then** it states that it cannot answer based on the provided text (e.g., "I don’t know based on the selected text.").

---

### Edge Cases

-   What happens when the user selects a very large block of text? Is there a character limit?
-   What happens if the user asks a question while another question is already being processed? The UI should indicate a busy state.
-   How does the system handle an error from the backend FastAPI service? The UI should display a user-friendly error message.
-   What is the behavior of the chatbot icon on very narrow screens (mobile)?

## Requirements *(mandatory)*

### Functional Requirements

-   **FR-000**: The Spec-3 agent has already been manually corrected to use the official OpenAI Agents SDK.
  This implementation MUST be reused as-is.
  The agent core must NOT be regenerated, refactored, or rewritten.
-   **FR-001**: The system MUST provide a floating chatbot icon visible across all pages of the Docusaurus site.
-   **FR-002**: Clicking the chatbot icon MUST toggle the visibility of the chat interface.
-   **FR-003**: The chat interface MUST display a conversation history with clear differentiation between user messages and agent responses.
-   **FR-004**: The system MUST allow users to submit questions through a text input in the chat interface.
-   **FR-005**: The frontend MUST capture user-selected text from the book content and send it to the backend along with the question.
-   **FR-006**: The backend MUST expose a single `/chat` endpoint using FastAPI.
-   **FR-007**: The `/chat` endpoint MUST accept a JSON payload with a `question` (string) and an optional `selected_text` (string).
-   **FR-008**: If `selected_text` is NOT provided, the backend MUST invoke the existing RAG agent in "Global Book RAG Mode" to retrieve context from Qdrant.
-   **FR-009**: If `selected_text` IS provided, the backend MUST invoke the agent in "Selected Text Mode," using the provided text as the sole context.
-   **FR-010**: The agent's core logic in `agent.py` MUST NOT be modified.
-   **FR-011**: The agent MUST respond "I don’t know based on the selected text." if the answer is not found in the context provided in "Selected Text Mode".

## Success Criteria *(mandatory)*

### Measurable Outcomes

-   **SC-001**: A floating chatbot icon is successfully rendered on all pages of the book.
-   **SC-002**: 100% of user-submitted questions in "Global Mode" are processed by the existing `agent.py` logic.
-   **SC-003**: 100% of user-submitted questions with selected text are processed using only that text as context.
-   **SC-004**: The end-to-end response time from submitting a question to receiving a response is less than 5 seconds for 90% of queries in a local development environment.
-   **SC-005**: The user can ask at least 10 questions sequentially in a single session without encountering any errors.
-   **SC-006**: The UI for the chatbot is confirmed to be visually clean, responsive, and user-friendly through informal user feedback.

## Out of Scope *(optional)*

-   User authentication or authorization.
-   Production deployment, hosting, or scaling considerations.
-   Streaming responses (i.e., "live typing" from the agent).
-   Persistence of chat history across sessions or devices.
-   Analytics, monitoring, or logging dashboards.
-   Re-embedding or re-ingestion of book data.