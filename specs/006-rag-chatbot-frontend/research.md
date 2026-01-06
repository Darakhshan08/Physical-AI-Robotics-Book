# Research & Decisions: RAG Chatbot Frontend

**Date**: 2025-12-29
**Author**: Gemini Agent

## 1. Frontend Component Implementation

### 1.1. Challenge
How to implement a floating chatbot component that is consistently visible across all pages of a Docusaurus website.

### 1.2. Research Summary
The investigation focused on Docusaurus's customization features. Key findings indicate two primary approaches:
1.  **Component Shadowing/Swizzling**: Docusaurus allows developers to override or wrap default theme components. Swizzling the root `Layout` component is the recommended approach for injecting site-wide functionality.
2.  **React Portals**: For UI elements that need to break out of their parent DOM hierarchy (like modals or floating buttons), React Portals are the standard solution. They allow a component to be rendered directly into the `document.body`, avoiding CSS stacking context or `overflow` issues.

The most effective solution combines both. By swizzling `@docusaurus/theme-classic/Layout` to wrap it, we can then use a React Portal within the wrapper to render the chatbot component into `document.body`. This ensures it is mounted once at the root level of the application and persists across all page navigations.

### 1.3. Decision
- **Action**: Use Docusaurus's **swizzling** feature to wrap the main `Layout` component.
- **Technology**: Implement the floating chatbot UI using a **React Portal**.
- **Rationale**: This approach is the official, recommended Docusaurus method for this exact use case. It is robust, minimally invasive, and guarantees the component will be present on all pages without interfering with the standard page layout.

## 2. Capturing Selected Text

### 2.1. Challenge
How to detect when a user has highlighted text on the page and provide a contextual action (e.g., an "Ask about selection" button) near the highlighted area.

### 2.2. Research Summary
The standard browser API for this is `window.getSelection()`. This object provides the selected text content (`.toString()`) and its position on the screen.
- To get the position, one must get the selection's `Range` object (`getRangeAt(0)`) and then call `getBoundingClientRect()` on the range. This returns a `DOMRect` object with `x`, `y`, `width`, and `height` properties.
- The most reliable event to listen for is the `mouseup` event on the `document`, as this signifies the user has completed their selection.

A custom React hook (`useTextSelection`) can encapsulate this logic, providing the selected text and its coordinates to any component that uses it. A separate component can then use these coordinates to position itself absolutely on the page.

### 2.3. Decision
- **Action**: Create a custom React hook (`useTextSelection`) that listens for `mouseup` events.
- **API**: The hook will return the selected text string and a `DOMRect` object for positioning.
- **UI**: A new component (e.g., `SelectionMenu`) will consume this hook and render a button at the calculated coordinates when text is selected.
- **Rationale**: This is a clean, reusable, and standard approach that relies on stable browser APIs. It decouples the selection detection logic from the UI that acts on it.

## 3. Frontend State Management

### 3.1. Challenge
Choose an appropriate state management solution for the chatbot component, which needs to handle the conversation history (an array of messages), loading status, and UI visibility.

### 2.2. Research Summary
Three options were evaluated:
1.  **`useState`**: Simple, but becomes cumbersome for managing multiple related state variables (e.g., updating messages and a loading flag simultaneously). It would require multiple `useState` calls and manual logic to keep them in sync.
2.  **`useReducer`**: A built-in React hook designed for more complex state logic. It allows for predictable state transitions and centralizes the update logic, making it a good fit for managing a "state machine" like a conversation.
3.  **Zustand**: A popular lightweight global state management library. It is excellent but introduces an external dependency. As the chatbot's state is largely self-contained, a global solution might be overkill.

### 2.3. Decision
- **Action**: Use the built-in **`useReducer`** hook.
- **Rationale**: `useReducer` is the best fit for this use case. It can manage the entire state of the conversation (messages array, loading status) within a single, organized object. This avoids the complexity of synchronizing multiple `useState` hooks while not requiring an external dependency like Zustand, which is more suitable for app-wide global state. The chatbot's UI visibility (open/closed) can be handled by a separate, simple `useState`.
