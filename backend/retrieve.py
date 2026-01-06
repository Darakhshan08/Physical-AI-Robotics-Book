import argparse
import cohere
import os
from qdrant_client import QdrantClient
from dotenv import load_dotenv

def load_env() -> None:
    """
    Loads environment variables from the .env file.
    """
    load_dotenv()

def get_cohere_client() -> cohere.Client:
    """
    Initializes and returns a Cohere client.

    Returns:
        cohere.Client: An initialized Cohere client.
    """
    return cohere.Client(os.getenv("COHERE_API_KEY"))

def get_qdrant_client() -> QdrantClient:
    """
    Initializes and returns a Qdrant client.

    Returns:
        QdrantClient: An initialized Qdrant client.
    """
    return QdrantClient(
        url=os.getenv("QDRANT_URL"), 
        api_key=os.getenv("QDRANT_API_KEY"),
    )

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Retrieve documents from Qdrant.")
    parser.add_argument("query", type=str, help="The query to search for.")
    args = parser.parse_args()

    load_env()
    cohere_client = get_cohere_client()
    
    query_embedding = cohere_client.embed(
        texts=[args.query],
        model="embed-english-v3.0",
        input_type="search_query"
    ).embeddings[0]

    qdrant_client = get_qdrant_client()

    # search_result = qdrant_client.search(
    #     collection_name="rag_embedding",
    #     query_vector=query_embedding, 
    #     limit=5
    # )

    search_result = qdrant_client.query_points(
    collection_name="reg_embedding",
    query=query_embedding,
    limit=5,
    with_payload=True
    )


    print(f"Query: {args.query}")
    print("\n" + "="*50)
    print("Retrieved Results:")
    print("="*50)
    for i, hit in enumerate(search_result.points):
         print(f"\n--- Result {i+1} ---")
         print(f"Score: {hit.score:.4f}")
         print(f"URL: {hit.payload.get('url', 'N/A')}")
         print(f"Source: {hit.payload.get('source', 'N/A')}")
         print(f"File Path: {hit.payload.get('file_path', 'N/A')}")
         print("\nText:")
         print(hit.payload['text'])
         print("-"*50)


