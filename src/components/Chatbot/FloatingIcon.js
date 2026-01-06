import React from 'react';
import './styles.css';

const FloatingIcon = ({ onClick }) => {
  return (
    <div 
      className="chatbot-floating-icon" 
      onClick={onClick}
      role="button"
      tabIndex={0} // Make it focusable
      aria-label="Toggle Chatbot"
      onKeyDown={(e) => {
        if (e.key === 'Enter' || e.key === ' ') {
          onClick();
        }
      }}
    >
      <span>?</span>
    </div>
  );
};

export default FloatingIcon;
