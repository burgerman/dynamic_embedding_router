# /dynamic_rag_agent/tools/registry_tool.py

import yaml

from der_tools.constant import *


def get_routable_sources() -> list[dict]:
    """
    Loads and parses the config.yaml file to provide a clean list of routable
    RAG sources. This list contains only the 'id' and 'description' for each
    source, which is the essential information for the routing tool.

    Returns:
        A list of dictionaries, where each dictionary represents a data source
        with its 'id' and 'description'.

    Raises:
        FileNotFoundError: If the config.yaml file cannot be found.
    """
    print("⚙️  Loading RAG sources from config...")
    try:
        with open(CONFIG_PATH, 'r') as f:
            config = yaml.safe_load(f)
    except FileNotFoundError:
        print(f"❌ Error: Configuration file not found at '{CONFIG_PATH}'")
        raise

    rag_sources = config.get('rag_sources', [])

    # Extract only the necessary fields for the router.
    routable_sources = [
        {'id': source['id'], 'description': source['description']}
        for source in rag_sources
    ]

    print(f"✅ Found {len(routable_sources)} routable source(s).")
    return routable_sources