import React, { useReducer, useState, useEffect } from 'react';
import './styles.css';

const initialState = {
  messages: [],
  isLoading: false,
};

function reducer(state, action) {
  switch (action.type) {
    case 'add_message':
      return {
        ...state,
        messages: [...state.messages, action.payload],
      };
    case 'set_loading':
      return {
        ...state,
        isLoading: action.payload,
      };
    default:
      throw new Error();
  }
}

const ChatWindow = ({ isOpen, textToAsk }) => {
  const [state, dispatch] = useReducer(reducer, initialState);
  const [inputText, setInputText] = useState('');

  useEffect(() => {
    if (textToAsk) {
      // Pre-fill the input or handle the context in another way
      // For now, we'll just log it and it will be used in the next message
    }
  }, [textToAsk]);

  if (!isOpen) {
    return null;
  }

  const handleSendMessage = async (e) => {
    e.preventDefault();
    if (!inputText.trim()) return;

    const userMessage = {
      id: Date.now(),
      text: inputText,
      sender: 'user',
    };
    dispatch({ type: 'add_message', payload: userMessage });
    dispatch({ type: 'set_loading', payload: true });

    const requestBody = {
      question: inputText,
      selected_text: textToAsk || null,
    };

    try {
      const response = await fetch('http://127.0.0.1:8000/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(requestBody),
      });

      if (!response.ok) {
        throw new Error('API request failed');
      }

      const data = await response.json();

      const agentMessage = {
        id: Date.now() + 1,
        text: data.answer,
        sender: 'agent',
      };
      dispatch({ type: 'add_message', payload: agentMessage });

    } catch (error) {
      console.error("Failed to send message:", error);
      const errorMessage = {
        id: Date.now() + 1,
        text: 'Sorry, something went wrong. Please try again.',
        sender: 'agent',
      };
      dispatch({ type: 'add_message', payload: errorMessage });
    } finally {
      dispatch({ type: 'set_loading', payload: false });
    }

    setInputText('');
    // Clear the selection context after it's been used
    if (textToAsk) {
      // This state is managed by the parent, but we could have a callback to clear it
    }
  };

  return (
    <div className="chatbot-window" role="dialog" aria-labelledby="chatbot-header">
      <div className="chatbot-header">
        <h3 id="chatbot-header">Chat with the Book</h3>
      </div>
      <div className="chatbot-messages" role="log" aria-live="polite">
        {state.messages.map((msg) => (
          <div key={msg.id} className={`chatbot-message ${msg.sender}`} role="status">
            {msg.text}
          </div>
        ))}
        {state.isLoading && <div className="chatbot-loading" role="status" aria-label="Agent is thinking">Thinking...</div>}
      </div>
      <div className="chatbot-input-form">
        <form onSubmit={handleSendMessage} style={{ display: 'flex', width: '100%' }}>
          <input
            type="text"
            placeholder="Ask a question..."
            value={inputText}
            onChange={(e) => setInputText(e.target.value)}
            aria-label="Your question"
          />
          <button type="submit" aria-label="Send message">Send</button>
        </form>
      </div>
    </div>
  );
};

export default ChatWindow;