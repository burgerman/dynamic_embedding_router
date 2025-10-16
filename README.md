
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
|-- main.py                 # Main entry point for the application
|-- requirements.txt        # Python dependencies
|-- der_tools/              # Core agent tools
|   |-- __init__.py
|   |-- agent.py            # Main agent logic orchestrating the tools
|   |-- constant.py         # Shared constants
|   |-- registry_tool.py    # Tool for reading RAG source configurations
|   |-- retriever_tool.py   # Tool for retrieving documents from Vector Search
|   |-- router_tool.py      # Tool for routing queries to the correct source
|   `-- .env                # For environment variables like API_KEY
`-- README.md
```

## Setup

1. **Clone the repository**

2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables**:

   - Create a `.env` file inside the `der_tools` directory.
   - Add your Google API key to the `.env` file:

     ```
     API_KEY=your_google_api_key_here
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

Execute the `main.py` script from the project root directory:

```bash
python main.py
```

The script will prompt you to enter a query. The agent will then process it, route it to the appropriate data source, retrieve relevant documents, and generate a final answer.

### Example

```
Please enter your query: What is the company's policy on remote work?

⚙️  Loading RAG sources from config...
✅ Found 2 routable source(s).
🧠 Routing query: 'What is the company's policy on remote work?'
✅ Routed to source: 'hr_policies'
🔎 Retrieving documents for query from source 'hr_policies'...
   - Using Google AI model: gemini-embedding-001
✅ Retrieved 5 document IDs.

Final Answer:
Based on the retrieved documents, the company offers flexible remote work options...
```
