import os
import argparse
from typing import Any, List, Optional

from dotenv import load_dotenv
import cohere
from qdrant_client import QdrantClient

from agents import (
    Agent,
    Runner,
    RunConfig,
    OpenAIChatCompletionsModel,
    AsyncOpenAI
)

# ---------------- ENV ----------------
def load_environment_variables() -> None:
    load_dotenv()
    required_vars = [
        "OPENROUTER_API_KEY",
        "QDRANT_URL",
        "QDRANT_API_KEY",
        "QDRANT_COLLECTION_NAME",
        "COHERE_API_KEY",
    ]
    for var in required_vars:
        if not os.getenv(var):
            raise ValueError(f"{var} environment variable not set.")

# ---------------- COHERE ----------------
# Clients should generally be initialized once globally or passed as dependencies
# instead of being created on every function call in an async context.
_cohere_client: Optional[cohere.Client] = None

def get_cohere_client() -> cohere.Client:
    global _cohere_client
    if _cohere_client is None:
        _cohere_client = cohere.Client(os.getenv("COHERE_API_KEY"))
    return _cohere_client

def get_embedding(text: str, cohere_client: cohere.Client) -> List[float]:
    response = cohere_client.embed(
        texts=[text],
        model="embed-english-v3.0",
        input_type="search_query"
    )
    return response.embeddings[0]

# ---------------- QDRANT ----------------
_qdrant_client: Optional[QdrantClient] = None

def get_qdrant_client() -> QdrantClient:
    global _qdrant_client
    if _qdrant_client is None:
        _qdrant_client = QdrantClient(
            url=os.getenv("QDRANT_URL"),
            api_key=os.getenv("QDRANT_API_KEY"),
        )
    return _qdrant_client

def search_qdrant(
    query_embedding: List[float],
    qdrant_client: QdrantClient,
    collection_name: str,
    limit: int = 5
) -> List[Any]:
    # Qdrant client methods are synchronous, so they can be called directly
    result = qdrant_client.query_points(
        collection_name=collection_name,
        query=query_embedding,
        limit=limit,
        with_payload=True
    )
    return result.points

def format_retrieved_chunks(search_results: List[Any]) -> str:
    context_parts = []
    for i, hit in enumerate(search_results):
        text = hit.payload.get("text", "")
        if text:
            context_parts.append(f"Document {i+1}:\n{text}\n")
    return "\n".join(context_parts)

# ---------------- AGENT ----------------
async def run_rag_agent(query: str, selected_text: Optional[str] = None) -> str:
    """
    Runs the RAG agent with a given query.
    If selected_text is provided, it's used as the only context.
    Otherwise, context is retrieved from Qdrant.
    """
    try:
        load_environment_variables() # Ensure env vars are loaded

        # OpenRouter client - should also be singleton for efficiency
        client = AsyncOpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=os.getenv("OPENROUTER_API_KEY")
        )

        # LLM Model
        model = OpenAIChatCompletionsModel(
            model="mistralai/devstral-2512:free",
            openai_client=client
        )

        instructions = (
            "You are a RAG assistant. Answer ONLY from the provided context.\n"
            "If the answer is not present, say: I don't know.\n"
            "Cite document numbers in your answer if they are present."
        )

        context_to_send = ""
        if selected_text:
            # Selected Text Mode
            context_to_send = f"Context:\n{selected_text}"
        else:
            # Global Book RAG Mode
            cohere_client = get_cohere_client()
            qdrant_client = get_qdrant_client()
            collection = os.getenv("QDRANT_COLLECTION_NAME")

            query_embedding = get_embedding(query, cohere_client)
            search_results = search_qdrant(
                query_embedding,
                qdrant_client,
                collection
            )
            context_to_send = format_retrieved_chunks(search_results)

        if not context_to_send.strip():
            return "I don't know. No relevant information found."

        # Agent
        agent = Agent(
            name="RAG_Agent",
            model=model,
            instructions=instructions
        )

        user_input = f"Context:\n{context_to_send}\n\nQuestion: {query}"

        # Runner - now using await Runner.run for async execution
        result = await Runner.run(agent, user_input)

        return result.final_output

    except Exception as e:
        print(f"Error in run_rag_agent: {e}")
        return "An error occurred while processing your request."


# ---------------- MAIN (for CLI usage) ----------------
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run a RAG agent")
    parser.add_argument("query", type=str, help="User question")
    parser.add_argument("--selected_text", type=str, default=None, help="Optional selected text for context")
    args = parser.parse_args()

    # For CLI usage, we need a way to run the async function
    import asyncio
    
    # Check if a default event loop is already running (e.g., in an IDE)
    try:
        loop = asyncio.get_running_loop()
    except RuntimeError: # No running event loop
        loop = None

    if loop and loop.is_running():
        print("An event loop is already running. Cannot run agent from CLI directly this way.")
        print("Consider running this script with `python -m asyncio` or `uvicorn` for proper async execution.")
        response = "Error: Event loop already running."
    else:
        response = asyncio.run(run_rag_agent(args.query, args.selected_text))
    
    print("\n--- Agent Response ---")
    print(response)
