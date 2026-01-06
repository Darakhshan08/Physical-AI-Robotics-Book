import React from 'react';
import '../Chatbot/styles.css';

const SelectionMenu = ({ selectedText, selectionRect, onAskAboutSelection }) => {
  if (!selectedText || !selectionRect) {
    return null;
  }

  const buttonStyle = {
    left: `${selectionRect.left + selectionRect.width / 2}px`,
    top: `${selectionRect.top - 40}px`,
    transform: 'translateX(-50%)',
  };

  const handleClick = () => {
    if (onAskAboutSelection) {
      onAskAboutSelection(selectedText);
    }
  };

  return (
    <div className="selection-menu" style={buttonStyle} role="tooltip" aria-label="Ask about selected text">
      <button onClick={handleClick} aria-label="Ask about selection" tabIndex={0}>
        Ask about selection
      </button>
    </div>
  );
};

export default SelectionMenu;
