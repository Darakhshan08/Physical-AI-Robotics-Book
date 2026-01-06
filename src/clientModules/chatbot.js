import React from 'react';
import { createRoot } from 'react-dom/client';
import Chatbot from '@site/src/components/Chatbot';

if (typeof window !== 'undefined') {
  window.addEventListener('load', () => {
    let chatbotRootEl = document.getElementById('chatbot-container');
    if (!chatbotRootEl) {
      chatbotRootEl = document.createElement('div');
      chatbotRootEl.id = 'chatbot-container';
      document.body.appendChild(chatbotRootEl);
    }
    const root = createRoot(chatbotRootEl);
    root.render(<Chatbot />);
  });
}
