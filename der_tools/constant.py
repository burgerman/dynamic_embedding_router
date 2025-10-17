NUM_NEIGHBORS = 5  # Number of documents to retrieve
CONFIG_PATH = '../config.yaml'

ROUTER_PROMPT_TEMPLATE = """
You are an intelligent routing agent. Your task is to analyze a user's query and a list of available data sources and determine which single data source is the most relevant for answering the query.
You must respond with ONLY the 'id' of the chosen vector store. Do not add anything else.

[Data Sources]
{sources_formatted}

[User Query]
{query}

Chosen ID:
"""