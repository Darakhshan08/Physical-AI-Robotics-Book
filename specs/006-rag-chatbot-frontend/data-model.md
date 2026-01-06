# Data Model: RAG Chatbot

**Date**: 2025-12-29
**Author**: Gemini Agent

This document outlines the data models for the frontend RAG chatbot component.

## 1. `Message`

Represents a single message in the conversation.

-   **`id`**: `string` (unique identifier, e.g., a timestamp or UUID)
-   **`text`**: `string` (the content of the message)
-   **`sender`**: `enum('user' | 'agent')` (indicates who sent the message)
-   **`status`** (optional): `enum('loading' | 'error')` (used for agent messages to indicate state)

### Example

```json
{
  "id": "1735495200000",
  "text": "What is Physical AI?",
  "sender": "user"
}
```

```json
{
  "id": "1735495201000",
  "text": "Physical AI refers to...",
  "sender": "agent",
  "status": null
}
```

## 2. `ConversationState`

Represents the entire state of the chat managed by the `useReducer` hook on the frontend.

-   **`messages`**: `Message[]` (an array of `Message` objects, representing the chat history)
-   **`isLoading`**: `boolean` (true when the agent is processing a query, false otherwise)

### Example

```json
{
  "messages": [
    {
      "id": "1735495200000",
      "text": "What is Physical AI?",
      "sender": "user"
    },
    {
      "id": "1735495201500",
      "text": "",
      "sender": "agent",
      "status": "loading"
    }
  ],
  "isLoading": true
}
```

## 3. API Payload (`/chat`)

Represents the JSON object sent to the FastAPI backend.

-   **`question`**: `string` (the user's query)
-   **`selected_text`**: `string | null` (the text selected by the user, if any)

### Example (Global Query)

```json
{
  "question": "What is ROS2?"
}
```

### Example (Selected Text Query)

```json
{
  "question": "What does this mean?",
  "selected_text": "URDFs are XML files used in ROS to model a robot's physical properties."
}
```
