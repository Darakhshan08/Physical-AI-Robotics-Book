# Quickstart: RAG Chatbot Frontend

**Date**: 2025-12-29
**Author**: Gemini Agent

This guide provides the essential steps to run the RAG Chatbot feature locally.

## 1. Prerequisites

-   You are on the `006-rag-chatbot-frontend` branch.
-   All backend dependencies are installed (`pip install -r backend/requirements.txt`).
-   All frontend dependencies are installed (`npm install`).
-   The Qdrant vector database is running and populated with the book's embeddings.

## 2. Running the Backend

The backend is a FastAPI application that serves the RAG agent.

1.  Navigate to the `backend` directory:
    ```bash
    cd backend
    ```

2.  Ensure you have a `.env` file with the necessary API keys (e.g., `OPENAI_API_KEY`, `COHERE_API_KEY`, `QDRANT_URL`).

3.  Run the FastAPI server using `uvicorn`:
    ```bash
    uvicorn main:app --reload
    ```

The API will be available at `http://127.0.0.1:8000`. You can access the OpenAPI documentation at `http://127.0.0.1:8000/docs`.

## 3. Running the Frontend

The frontend is the Docusaurus website which will now include the chatbot UI.

1.  Navigate to the root of the project.

2.  Start the Docusaurus development server:
    ```bash
    npm start
    ```

The website will be available at `http://localhost:3000`.

## 4. How to Test

1.  Open your browser to `http://localhost:3000`.
2.  **Global Query**:
    -   Click the floating chatbot icon in the bottom-right corner.
    -   Type a question about the book (e.g., "What is ROS2?") and press Enter.
    -   Verify that you receive a relevant answer.
3.  **Selected Text Query**:
    -   Navigate to any chapter in the book.
    -   Highlight a sentence or paragraph with your mouse.
    -   A button labeled "Ask about selection" should appear. Click it.
    -   The chatbot will open. Ask a question specifically about the text you highlighted.
    -   Verify the answer is based only on the text you selected.
    -   Ask a question that *cannot* be answered by the selected text and verify the agent responds with "I don’t know based on the selected text."
