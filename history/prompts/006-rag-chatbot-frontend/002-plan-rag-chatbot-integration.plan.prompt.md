---
id: 2
title: Plan RAG Chatbot Integration
stage: plan
date: 2025-12-29
surface: agent
model: gemini-cli
feature: 006-rag-chatbot-frontend
branch: 006-rag-chatbot-frontend
user: User
command: /sp.plan
labels: [plan, rag, chatbot, frontend, fastapi, react]
links:
  spec: specs/006-rag-chatbot-frontend/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/006-rag-chatbot-frontend/plan.md
  - specs/006-rag-chatbot-frontend/research.md
  - specs/006-rag-chatbot-frontend/data-model.md
  - specs/006-rag-chatbot-frontend/quickstart.md
  - specs/006-rag-chatbot-frontend/contracts/openapi.yml
tests:
  - none
---

## Prompt

/sp.plan Plan FastAPI, frontend chatbot, and UI integration to complete the RAG agent system with global and selected-text question answering

---

## 🔧 Technical Scope

### 🧠 Backend (FastAPI)

- Create a FastAPI application in the backend 
- Accept user queries from the frontend via the `/chat` endpoint
- Pass the user query (and optional selected text) to the existing agent invocation function
- Return the agent’s generated response back to the frontend in a structured JSON format 
- Import and reuse the existing agent from `backend/agent.py`  
- Agent implementation **MUST remain unchanged**  
- Reuse the manually corrected **Spec-3 agent** using the official **OpenAI Agents SDK**  
- Expose a **POST** endpoint (e.g., `/chat`) that:
  - Accepts a JSON payload containing:
    - `question` (string, required)
    - `selected_text` (string, optional)

---

## 🔀 Query Mode Handling

### 🌍 Global Book RAG Mode (default)

- Triggered when `selected_text` is **NOT provided**
- Pass the `question` to the existing agent
- Agent retrieves context from **Qdrant**
- Agent generates an answer **strictly from retrieved chunks**

### ✂️ Selected Text Mode (NEW)

- Triggered when `selected_text` **IS provided**
- **Bypass Qdrant retrieval**
- Inject `selected_text` directly as the **only allowed context**
- Invoke the existing agent logic **without modifying its core**
- If the answer is not found in the selected text, return:

> “I don’t know based on the selected text.”

---

## ⚠️ Error Handling

- Handle basic backend errors:
  - Empty or missing `question`
  - Invalid payload format
  - Agent execution failures
- Return **user-friendly error messages** to the frontend

---

## 🖥️ Frontend (Chatbot UI)

- Build a web-based chatbot interface:
  - HTML/JS **or**
  - Docusaurus React component
- Add a **floating chatbot icon/button** fixed on all book pages
- Clicking the icon toggles the chatbot **open and closed**

---

## 🎨 Chatbot UI Design

- Clean and attractive chat window with:
  - Scrollable message area
  - Input field for user questions
  - Send button
- Clearly distinguish:
  - User messages
  - Agent responses
- Responsive layout that does **not obstruct** main content

---

## ✂️ Selected Text Interaction (NEW)

- Allow users to select text from the book content
- When text is selected:
  - Capture the selected text
  - Provide an action (e.g., button or context option) to **“Ask about selection”**
- When the user asks a question:
  - Send both `question` and `selected_text` to the FastAPI `/chat` endpoint
- Ensure:
  - Selected text is sent **only when explicitly chosen**
  - Normal questions continue to work **without selection**

---

## 🔗 Frontend–Backend Integration

- Connect frontend to FastAPI using HTTP requests (`fetch` / AJAX)
- Send requests to `/chat` with:
  - Question only → **Global Book RAG Mode**
  - Question + selected text → **Selected Text Mode**
- Receive and render agent responses dynamically
- Allow **multiple consecutive questions** in a single session

---

## 🧪 Validation & Testing

- Verify full end-to-end flow:
  - User opens chatbot via floating icon
  - User asks a general book question
  - Agent retrieves context from Qdrant
  - Answer is displayed in the chatbot
- Verify selected-text flow:
  - User selects text in the book
  - User asks a question about that text
  - Agent answers strictly from selected text
  - Out-of-context questions return the fallback response
- Confirm:
  - No changes were required to agent core logic
  - Both modes work reliably in local development

---

## 📦 Deliverables

- FastAPI backend exposing a `/chat` endpoint  
- Floating chatbot icon with toggle behavior  
- Clean, responsive chatbot UI  
- Support for:
  - Global book questions
  - Selected-text-only questions  
- Demonstration of complete end-to-end RAG interaction

---

## 🚫 Exclusions

- No changes to agent or vector retrieval logic  
- No authentication or authorization  
- No production deployment or scaling  
- No streaming responses  
- No long-term chat history persistence  
- No analytics or monitoring dashboards

## Response snapshot

I have completed the planning phase for the `rag-chatbot-frontend` feature. This included researching technical approaches, defining the data model and API contracts, and creating a quickstart guide. The `plan.md` has been updated with all the details.

## Outcome

- ✅ Impact: A comprehensive implementation plan for the RAG chatbot frontend has been created. All necessary design artifacts are in place.
- 🧪 Tests: No tests were run.
- 📁 Files: 
  - `specs/006-rag-chatbot-frontend/plan.md`
  - `specs/006-rag-chatbot-frontend/research.md`
  - `specs/006-rag-chatbot-frontend/data-model.md`
  - `specs/006-rag-chatbot-frontend/quickstart.md`
  - `specs/006-rag-chatbot-frontend/contracts/openapi.yml`
  - `history/prompts/006-rag-chatbot-frontend/002-plan-rag-chatbot-integration.plan.prompt.md`
- 🔁 Next prompts: /sp.tasks
- 🧠 Reflection: The PowerShell scripts are inconsistent in this environment. The agent-native fallback for PHR creation is reliable. The detailed plan is now ready for task breakdown.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
