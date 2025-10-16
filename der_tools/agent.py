from google.adk.agents.llm_agent import Agent
from der_tools.registry_tool import get_routable_sources
from der_tools.router_tool import route_to_source
from der_tools.retriever_tool import retrieve_from_source

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='A helpful assistant for user queries.',
    instruction='Answer user queries to the best of your knowledge of Technical documentations and HR Policies',
)

def run_agent(query: str) -> str:
    """
    Runs the RAG agent workflow.

    Args:
        query: The user's query.

    Returns:
        The final answer from the agent.
    """
    # 1. Get routable sources
    sources = get_routable_sources()

    # 2. Route to the best source
    source_id = route_to_source(query, sources)

    # 3. Retrieve documents from the selected source
    retrieved_docs = retrieve_from_source(query, source_id)

    # 4. Generate a response using the retrieved documents
    prompt = f"""
    User Query: {query}

    Retrieved Documents:
    {retrieved_docs}

    Please answer the user's query based on the retrieved documents.
    """
    response = root_agent.generate(prompt)
    return response