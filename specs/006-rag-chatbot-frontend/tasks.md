# Tasks: RAG Chatbot Frontend Integration

**Input**: Design documents from `specs/006-rag-chatbot-frontend/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2)

## Phase 1: Backend Setup (FastAPI)

**Purpose**: Create the FastAPI server to expose the RAG agent via an API.

- [X] T001 Add `fastapi` and `uvicorn` to `backend/pyproject.toml`.
- [X] T002 Create the FastAPI application entry point in `backend/main.py`.
- [X] T003 In `backend/main.py`, implement the `/chat` POST endpoint according to `contracts/openapi.yml`.
- [X] T004 In `backend/main.py`, add logic to the `/chat` endpoint to read the `question` and optional `selected_text` from the request body.
- [X] T005 [P] In `backend/main.py`, import the existing agent function from `backend/rag_agent.py`.
- [X] T006 Implement the mode-switching logic: if `selected_text` is present, call the agent with it as context; otherwise, call the agent to perform the global RAG query.
- [X] T007 Ensure the agent's JSON response is correctly returned by the endpoint.

**Checkpoint**: The FastAPI backend is runnable (`uvicorn main:app --reload`) and the `/chat` endpoint is functional and testable via tools like `curl` or Postman.

---

## Phase 2: Frontend Foundation (Docusaurus & React)

**Purpose**: Set up the foundational React components for the chatbot UI.

**⚠️ CRITICAL**: Phase 1 should be complete to allow for frontend testing against the API.

- [X] T008 [P] Create a new directory for the client module at `src/clientModules/`.
- [X] T009 Create the client module file `src/clientModules/chatbot.js`.
- [X] T010 Create the main chatbot component directory `src/components/Chatbot/`.
- [X] T011 [P] Create the floating icon component in `src/components/Chatbot/FloatingIcon.js`.
- [X] T012 [P] Create the main chat window component in `src/components/Chatbot/ChatWindow.js`.
- [X] T013 Create the main `Chatbot` container component in `src/components/Chatbot/index.js`. This component will manage the state for the icon and window.
- [X] T014 In `src/clientModules/chatbot.js`, add the logic to create a root DOM element and render the `<Chatbot />` component into it using `createRoot`.

**Checkpoint**: A floating chatbot icon appears on all pages. Clicking it toggles the visibility of an empty chat window.

---

## Phase 3: User Story 1 - Global Book Question 🎯 MVP

**Goal**: Allow users to ask a general question about the book and receive an answer from the full RAG pipeline.

**Independent Test**: Open the chatbot, ask a question, and receive a relevant answer from the backend.

### Implementation for User Story 1

- [X] T015 [US1] In `src/components/Chatbot/ChatWindow.js`, build the UI to display the list of messages from the `useReducer` state.
- [X] T016 [US1] [P] In `src/components/Chatbot/ChatWindow.js`, add a text input and a "Send" button for user queries.
- [X] T017 [US1] Implement the `fetch` API call. When the user sends a message, dispatch an action to the reducer to add the user's message to the state, and then send a POST request to `http://127.0.0.1:8000/chat` with the `{ "question": "..." }` payload.
- [X] T018 [US1] While the request is pending, dispatch an action to set `isLoading` to true and display a loading indicator in the UI.
- [X] T019 [US1] Upon receiving a response from the backend, dispatch an action to add the agent's message to the state and set `isLoading` to false.
- [X] T020 [US1] [P] Implement basic error handling to display a message in the chat window if the API call fails.

**Checkpoint**: User Story 1 is fully functional. The user can have a complete conversation with the RAG agent in "Global Book RAG Mode".

---

## Phase 4: User Story 2 - Selected Text Question

**Goal**: Allow users to ask a question about a specific piece of text they've highlighted on the page.

**Independent Test**: Select text, click the contextual button, ask a question, and receive an answer based only on that selected text.

### Implementation for User Story 2

- [X] T021 [US2] Create the `useTextSelection` hook in `src/hooks/useTextSelection.js` based on the research in `research.md`.
- [X] T022 [US2] [P] Create the `SelectionMenu` component in `src/components/SelectionMenu/index.js` which displays a button when text is selected.
- [X] T023 [US2] In `src/components/Chatbot/index.js`, integrate the `useTextSelection` hook and render the `SelectionMenu` component.
- [X] T024 [US2] When the "Ask about selection" button in `SelectionMenu` is clicked, it should open the chat window and pass the selected text to the `ChatWindow` component.
- [X] T025 [US2] Modify the `ChatWindow` component to accept the `selected_text` as a prop.
- [X] T026 [US2] Update the `fetch` API call logic: if `selected_text` is present, include it in the POST request payload to the `/chat` endpoint.
- [X] T027 [US2] Test the fallback case: ask a question that cannot be answered by the selected text and verify the agent returns "I don’t know based on the selected text." (Implementation complete, validation in T030)

**Checkpoint**: User Story 2 is fully functional. Users can seamlessly switch between global and selected-text query modes.

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Final improvements and validation.

- [X] T028 [P] Create `src/components/Chatbot/styles.css` and apply styling to all new components for a clean and responsive user experience.
- [X] T029 [P] Add ARIA attributes and ensure keyboard accessibility for the chatbot.
- [X] T030 Perform final end-to-end testing of all scenarios described in `quickstart.md`.

---

## Dependencies & Execution Order

- **Phase 1 (Backend)** and **Phase 2 (Frontend Foundation)** can be worked on in parallel.
- **Phase 3 (US1)** depends on the completion of both Phase 1 and Phase 2.
- **Phase 4 (US2)** depends on the completion of Phase 3, as it modifies the chat window behavior.
- **Phase 5 (Polish)** depends on all previous phases being complete.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1.  Complete Phase 1: Backend Setup.
2.  Complete Phase 2: Frontend Foundation.
3.  Complete Phase 3: User Story 1.
4.  **STOP and VALIDATE**: Test the global chatbot functionality thoroughly. At this point, the core feature is delivered.

### Incremental Delivery

1.  Complete and deploy the MVP (US1).
2.  Add User Story 2 functionality (Phase 4).
3.  Complete Polish tasks (Phase 5).
