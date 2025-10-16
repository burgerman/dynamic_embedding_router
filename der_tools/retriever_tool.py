# /dynamic_rag_agent/tools/retriever_tool.py

import yaml
import google.generativeai as genai
from sentence_transformers import SentenceTransformer
from google.cloud import aiplatform
from der_tools.constant import *

def retrieve_from_source(query: str, source_id: str) -> list[str]:
    """
    Retrieves relevant document chunks from a specified Google Cloud Vector Search
    index. It dynamically loads the correct embedding model based on the source's
    configuration.

    Args:
        query: The user's query string.
        source_id: The ID of the target RAG source (e.g., "tech_docs").

    Returns:
        A list of strings, where each string is the content of a retrieved document.
        In this POC, it returns the datapoint IDs from Vector Search.

    Raises:
        ValueError: If the provided source_id is not found in the config or if
                    the embedding model is not supported.
    """
    print(f"🔎 Retrieving documents for query from source '{source_id}'...")

    # 1. Load full configuration to get model and connector details
    with open(CONFIG_PATH, 'r') as f:
        config = yaml.safe_load(f)

    source_config = next((s for s in config['rag_sources'] if s['id'] == source_id), None)

    if not source_config:
        raise ValueError(f"Invalid source_id: '{source_id}' not found in configuration.")

    # 2. Dynamically embed the query based on the source's model
    embedding_model_name = source_config['embedding_model_name']
    query_embedding = []

    try:
        # Try to load as a SentenceTransformer model
        model = SentenceTransformer(embedding_model_name)
        print(f"   - Using SentenceTransformer model: {embedding_model_name}")
        query_embedding = model.encode(query).tolist()
    except (OSError, ValueError):
        # If it fails, assume it's a Google AI model
        print(f"   - Using Google AI model: {embedding_model_name}")
        # The API expects the format "models/embedding-001"
        api_model_name = f"models/{embedding_model_name}"
        result = genai.embed_content(model=api_model_name, content=query)
        query_embedding = result['embedding']

    # 3. Connect to Google Cloud Vector Search and execute the search
    connector_uri = source_config['connector']

    # Parse the connector URI to get project, location, and index ID
    # Format: "vertexai://projects/{proj}/locations/{loc}/indexes/{index_id}"
    parts = connector_uri.replace("vertexai://", "").split("/")
    project = parts[1]
    location = parts[3]
    index_id = parts[5]

    # Initialize the Vector Search client
    aiplatform.init(project=project, location=location)
    index = aiplatform.MatchingEngineIndex(index_name=index_id)

    # Perform the search
    neighbors = index.find_neighbors(
        queries=[query_embedding],
        num_neighbors=NUM_NEIGHBORS
    )

    # 4. Process and return results
    # A production system would use these IDs to look up full documents in a
    # separate document store (e.g., Firestore, Cloud Storage).
    # For this POC, we return the retrieved datapoint IDs as a proxy for content.
    retrieved_ids = []
    if neighbors and neighbors[0]:
        retrieved_ids = [neighbor.id for neighbor in neighbors[0]]

    print(f"✅ Retrieved {len(retrieved_ids)} document IDs.")
    return retrieved_ids