from google.adk.agents.llm_agent import Agent
from der_tools.registry_tool import get_routable_sources
from der_tools.router_tool import route_to_source
from der_tools.retriever_tool import retrieve_from_source
from google.adk.tools import google_search
from constant import *


def run_agent(query: str) -> str:
    """
    Runs the RAG agent workflow.

    Args:
        query: The user's query.

    Returns:
    The prompt with user query and retrieved knowledge from a certain vector store.
    """
    # 1. Get routable sources
    sources = get_routable_sources()

    # 2. Route to the best source
    source_id = route_to_source(query, sources)

    # 3. Retrieve documents from the selected source
    retrieved_docs = retrieve_from_source(query, source_id)

    query_knowledge = AGENT_PROMPT.format(query=query, retrieved_docs=retrieved_docs)
    return query_knowledge


root_agent = Agent(
    model=GOOGLE_MODEL,
    name=AGENT_NAME,
    description=AGENT_DESCRIPTION,
    instruction=AGENT_INSTRUCTION,
    tools=[run_agent, google_search],
    output_key="agent_answer_output",
)