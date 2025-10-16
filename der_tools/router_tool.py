# /dynamic_rag_agent/tools/router_tool.py
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
from der_tools.constant import *
load_dotenv()

# Ensure your GOOGLE_API_KEY is set as an environment variable
# genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

def route_to_source(query: str, sources: list[dict]) -> str:
    """
    Uses a large language model to select the most appropriate RAG source
    for a given user query based on the sources' descriptions.

    Args:
        query: The user's query string.
        sources: A list of available RAG sources, each with an 'id' and 'description'.

    Returns:
        The 'id' of the single most relevant RAG source as a string.
    """
    print(f"🧠 Routing query: '{query}'")

    # Highly-directive system prompt for the LLM
    prompt_template = """You are an intelligent routing agent. Your task is to analyze a user's query and a list of available data sources and determine which single data source is the most relevant for answering the query.

You must respond with ONLY the 'id' of the chosen vector store. Do not add anything else.

[Data Sources]
{sources_formatted}

[User Query]
{query}

Chosen ID:"""

    # Format the sources for inclusion in the prompt
    sources_formatted = "\n".join(
        [f"- id: {s['id']}, description: {s['description']}" for s in sources]
    )

    prompt = prompt_template.format(sources_formatted=sources_formatted, query=query)
    contents = types.Content(role='user', parts=[types.Part.from_text(text=f"{prompt}")])
    # Initialize the model (ensure API key is configured)
    ai_client = genai.Client(api_key=os.environ.get('API_KEY'))
    response = ai_client.models.generate_content(model="gemini-2.5-flash", contents=contents)

    # Clean up the response to get only the ID
    selected_id = response.text.strip()

    print(f"✅ Routed to source: '{selected_id}'")
    return selected_id