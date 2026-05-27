# RAG Backend API

A modular Retrieval-Augmented Generation (RAG) backend built using FastAPI.

## Features

- Upload PDF/TXT documents
- Two selectable chunking strategies
  - Fixed Chunking
  - Recursive Chunking
- Generate embeddings using Sentence Transformers
- Store vectors in Qdrant
- Store metadata in SQLite
- Conversational RAG API
- Multi-turn chat support
- Interview booking API
- Clean modular architecture

---

## Tech Stack

- FastAPI
- Qdrant
- SQLite
- SQLAlchemy
- HuggingFace Transformers
- Sentence Transformers

---

## APIs

### Upload API

POST `/upload`

Upload `.pdf` or `.txt` documents.

Supports chunking strategy selection:

- fixed
- recursive

---

### Chat API

POST `/chat`

Ask questions from uploaded documents.

Supports multi-turn conversations using session IDs.

Example:

```json
{
  "session_id": "abc123",
  "message": "What are compulsory subjects?"
}
```