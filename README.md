# RAG Implementation

A practical Retrieval-Augmented Generation (RAG) implementation that combines document retrieval with a language model to produce grounded answers. This project demonstrates how to ingest documents, build embeddings, search relevant context, and generate responses based on retrieved information.

## Features

- Document ingestion and text chunking
- Embedding generation and vector similarity search
- Context-aware prompt construction
- Retrieval-grounded answer generation
- Clear, modular structure for experimentation

## Requirements

- Python 3.9 or newer
- A language model provider and API key, depending on the implementation
- Required Python packages listed in `requirements.txt`

## Installation

```bash
git clone <repository-url>
cd rag-implementation
python -m venv .venv
source .venv/bin/activate
uv pip install -r requirements.txt
```

On Windows, activate the virtual environment with:

```powershell
.venv\Scripts\activate
```

## Configuration

Copy the example environment file and add the required credentials:

```bash
cp .env.example .env
```

Then configure the variables used by the application, such as:

```dotenv
GROQ_API_KEY=your_api_key
EMBEDDING_MODEL=your_embedding_model
CHAT_MODEL=your_chat_model
```

The available configuration may vary based on the provider and implementation used.

## Usage

Install the dependencies, configure the environment, and start the application using the command provided by the project's entry-point script.

```bash
python main.py
```

Place PDF source documents in `data/`, then run the indexing or ingestion step before asking questions. Keep notebooks in a separate `notebooks/` directory; use `src/` for reusable application code rather than notebooks.

## Project Structure

```text
rag-implementation/
├── data/               # Source documents
├── notebooks/          # Jupyter notebooks and experiments
├── src/                # Reusable application modules (if applicable)
├── main.py             # Application entry point
├── requirements.txt    # Python dependencies
└── README.md
```

## How It Works

1. Documents are loaded and split into smaller chunks.
2. Each chunk is converted into a vector embedding.
3. Relevant chunks are retrieved for a user query using similarity search.
4. Retrieved context is inserted into a prompt.
5. The language model generates an answer grounded in that context.

## Contributing

Contributions are welcome. Please open an issue for significant changes or submit a pull request with a clear description of the update.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
