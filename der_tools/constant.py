import os

NUM_NEIGHBORS = 5  # Number of documents to retrieve
CONFIG_PATH = '../config.yaml'
GOOGLE_MODEL = os.getenv("GOOGLE_MODEL", "gemini-2.5-flash")
AGENT_NAME = 'root_agent'
AGENT_DESCRIPTION = 'A helpful routing assistant for user queries.'
AGENT_INSTRUCTION = 'Answer user queries to the best of your knowledge of Technical documentations and HR Policies'

ROUTER_PROMPT_TEMPLATE = """
You are an intelligent routing agent. Your task is to analyze a user's query and a list of available data sources and determine which single data source is the most relevant for answering the query.
You must respond with ONLY the 'id' of the chosen vector store. Do not add anything else.

[Data Sources]
{sources_formatted}

[User Query]
{query}

Chosen ID:
"""

AGENT_PROMPT = """
User Query: {query}

Retrieved Documents:
{retrieved_docs}

Please answer the user's query based on the retrieved documents.
"""