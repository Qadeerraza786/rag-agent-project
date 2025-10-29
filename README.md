# RAG Agent Project

This repository is a small scaffold for a Retrieval-Augmented Generation (RAG) agent. It includes:

- ingestion: loaders, chunking, embedding & upsert helpers
- rag: retriever, prompts, and a simple chain
- api: a FastAPI app and pydantic schemas
- eval: a basic evaluation script

Quick start
1. Copy `.env.example` to `.env` and fill in API keys.
2. Create/put your PDF knowledge base in `data/docs/` named as you like.
3. Install dependencies: `pip install -r requirements.txt`.
4. Start the API: `uvicorn api.app:app --reload --host 0.0.0.0 --port 8000`

See the files in the repo for implementation details and extension points.
