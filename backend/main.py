from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from fastapi.middleware.cors import CORSMiddleware # Import CORSMiddleware

from rag_agent import run_rag_agent

app = FastAPI()

# Configure CORS
origins = [
    "http://localhost", # For local development
    "http://localhost:3000", # Default Docusaurus port
    # Add other origins as needed for deployment
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    question: str
    selected_text: Optional[str] = None

class ChatResponse(BaseModel):
    answer: str

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    Accepts a user's question and optionally a block of selected text. 
    If selected text is provided, the query is answered based only on that context.
    Otherwise, a RAG pipeline is used to answer from the entire book.
    """
    if not request.question:
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    try:
        # Call the refactored RAG agent function
        response_text = await run_rag_agent(request.question, request.selected_text) # Added await
        return ChatResponse(answer=response_text)
    except Exception as e:
        # Log the exception here if you have a logger configured
        print(f"An error occurred: {e}")
        raise HTTPException(status_code=500, detail="An error occurred while processing the request.")

@app.get("/")
def read_root():
    return {"message": "Welcome to the RAG Chatbot API"}