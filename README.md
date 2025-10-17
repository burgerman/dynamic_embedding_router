
# Dynamic Embedding Router for RAG

This project demonstrates a sophisticated Retrieval-Augmented Generation (RAG) system that dynamically routes user queries to the most appropriate data source and utilizes the corresponding embedding model at runtime. This allows for a flexible and scalable architecture where different knowledge domains are handled by specialized models.

## Features

- **Dynamic Routing**: Intelligently selects the best RAG source for a given query.
- **Pluggable Data Sources**: Easily configure new data sources and embedding models via a simple `config.yaml`.
- **Multi-Model Support**: Seamlessly handles different embedding models (e.g., SentenceTransformers, Google AI Platform models) at query time.
- **Extensible**: Built with a modular tool-based architecture that is easy to extend.

## Project Structure

```
/dynamic_embedding_router
|-- config.yaml             # Configuration for RAG sources and embedding models
|-- requirements.txt        # Python dependencies
|-- der_tools/              # Core agent tools
|   |-- __init__.py
|   |-- agent.py            # Main agent logic orchestrating the tools
|   |-- constant.py         # Shared constants
|   |-- registry_tool.py    # Tool for reading RAG source configurations
|   |-- retriever_tool.py   # Tool for retrieving documents from Vector Search
|   `-- router_tool.py      # Tool for routing queries to the correct source
`-- README.md
```

## Setup

1. **Clone the repository**

2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

   3. **Configure Environment Variables**:

      - The agent requires a Google API key. You can set the `GOOGLE_API_KEY` environment variable in your shell, or create a `.env` file in the project root.
      - If you create a `.env` file, add your Google API key to it:

        ```
        GOOGLE_API_KEY=your_google_api_key_here
        ```
      - You can also add a certain Google Model to it
        ```
        GOOGLE_MODEL=gemini-2.5-pro
        ```

4. **Configure RAG Sources**:

   - Open `config.yaml`.
   - For each `rag_source`, replace the placeholder `connector` details with your actual Google Cloud Vector Search endpoint information.

     ```yaml
     rag_sources:
       - id: "tech_docs"
         ...
         connector: "vertexai://projects/YOUR_PROJECT_ID/locations/YOUR_LOCATION/indexEndpoints/YOUR_TECH_ENDPOINT_ID"
       - id: "hr_policies"
         ...
         connector: "vertexai://projects/YOUR_PROJECT_ID/locations/YOUR_LOCATION/indexEndpoints/YOUR_HR_ENDPOINT_ID"
     ```

## How to Run

Run the agent from the terminal using the ADK CLI:

```bash
adk run der_tools
```

Once the agent is running, you can type your queries in the terminal. To exit, type `exit`.

### Example

```bash
$ adk run der_tools

You: What is the company's policy on remote work?
Agent: 

Final Answer:
Based on the retrieved documents, the company offers flexible remote work options...

You: exit
Exiting chat.
```
