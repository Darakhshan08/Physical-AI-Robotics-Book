# Quickstart: RAG Retrieval Validation

This guide explains how to set up the environment and run the retrieval validation script.

## Prerequisites

- Python 3.11+
- `uv` package manager installed (`pip install uv`)
- Qdrant Cloud URL and API key
- Cohere API key

## Setup

1.  **Create a virtual environment:**
    ```bash
    uv venv
    source .venv/bin/activate
    ```

2.  **Install dependencies:**
    ```bash
    uv pip install qdrant-client cohere python-dotenv
    ```

3.  **Create a `.env` file** in the root of the project and add your credentials:
    ```
    QDRANT_URL="your_qdrant_cloud_url"
    QDRANT_API_KEY="your_qdrant_api_key"
    COHERE_API_KEY="your_cohere_api_key"
    ```

## Running the Validation

Execute the validation script from the root of the project:

```bash
python scripts/run_validation.py
```

The script will run a series of test queries against the vector database and log the results, including the retrieved content, metadata, and similarity scores. It will print a summary of the validation checks.
