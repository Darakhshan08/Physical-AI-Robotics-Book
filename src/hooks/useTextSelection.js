import { useState, useEffect, useCallback } from 'react';

export const useTextSelection = () => {
  const [selectedText, setSelectedText] = useState('');
  const [selectionRect, setSelectionRect] = useState(null);

  const handleSelectionChange = useCallback(() => {
    const selection = window.getSelection();
    const text = selection.toString().trim();

    if (text.length > 0) {
      const range = selection.getRangeAt(0);
      const rect = range.getBoundingClientRect();
      setSelectedText(text);
      setSelectionRect({
        left: rect.left + window.scrollX,
        top: rect.top + window.scrollY,
        width: rect.width,
        height: rect.height,
      });
      console.log('Text selected:', text, 'Rect:', rect); // Debugging log
    } else {
      setSelectedText('');
      setSelectionRect(null);
      console.log('Selection cleared'); // Debugging log
    }
  }, []);

  useEffect(() => {
    const handleMouseUp = () => {
      // Use a timeout to allow the selection to be cleared before re-evaluating
      setTimeout(handleSelectionChange, 10);
    };

    document.addEventListener('mouseup', handleMouseUp);

    return () => {
      document.removeEventListener('mouseup', handleMouseUp);
    };
  }, [handleSelectionChange]);

  const clearSelection = () => {
    setSelectedText('');
    setSelectionRect(null);
    if (window.getSelection) {
      window.getSelection().removeAllRanges();
    }
  }

  return { selectedText, selectionRect, clearSelection };
};
