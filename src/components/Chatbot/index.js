import React, { useState } from 'react';
import FloatingIcon from './FloatingIcon';
import ChatWindow from './ChatWindow';
import { useTextSelection } from '@site/src/hooks/useTextSelection';
import SelectionMenu from '@site/src/components/SelectionMenu';

const Chatbot = () => {
  const [isOpen, setIsOpen] = useState(false);
  const { selectedText, selectionRect, clearSelection } = useTextSelection();
  const [textToAsk, setTextToAsk] = useState(null);

  const toggleChatWindow = () => {
    setIsOpen(!isOpen);
    // If we open the chat, clear any selection context that hasn't been used
    if (!isOpen) {
      setTextToAsk(null);
      clearSelection();
    }
  };

  const handleAskAboutSelection = (text) => {
    setTextToAsk(text);
    setIsOpen(true);
    clearSelection();
  };

  return (
    <>
      <FloatingIcon onClick={toggleChatWindow} />
      <SelectionMenu 
        selectedText={selectedText} 
        selectionRect={selectionRect}
        onAskAboutSelection={handleAskAboutSelection} 
      />
      <ChatWindow isOpen={isOpen} textToAsk={textToAsk} />
    </>
  );
};

export default Chatbot;
