

# Engineering Interview Knowledge Assistant (RAG)

A **Retrieval-Augmented Generation (RAG)** system designed to assist with engineering interview preparation by retrieving relevant technical knowledge using **vector similarity search** and generating **grounded answers**.

The system is architected with **Endee** as the primary vector database and exposed via a **FastAPI service**.

---

##  Problem Statement

Traditional keyword-based search fails to capture semantic intent in technical questions, especially in areas like system design, backend engineering, and distributed systems.

This project demonstrates how **vector search + RAG** can be used to build an intelligent knowledge assistant that retrieves semantically relevant information and produces grounded responses for interview preparation.

---

##  Solution Overview

The system follows a standard **RAG pipeline**:

1. Engineering interview documents are ingested and chunked
2. Chunks are converted into vector embeddings
3. Embeddings are stored in a vector database (Endee-ready)
4. User queries are embedded and matched via vector similarity search
5. Retrieved context is used to generate grounded answers

---

##  System Architecture

```
Documents
   ↓
Chunking
   ↓
Embedding
   ↓
Vector Store (Endee / Mock)
   ↓
Similarity Retrieval
   ↓
Grounded Answer Generation
   ↓
FastAPI /query Endpoint
```

---

##  Vector Database: Endee

This project is **designed with Endee as the production vector database**.

Endee is a high-performance vector database optimized for semantic search, RAG, and AI workloads.
To ensure clean architecture and testability, the system interacts with the vector database via a **VectorStore abstraction**.

### Design Choice

* `EndeeVectorStore`: Designed client for Endee integration
* `MockVectorStore`: In-memory fallback used for local development and demos

This allows the RAG pipeline to be fully implemented and validated **without changing architecture**, while keeping Endee as the intended production backend.

> Once the Endee runtime and API contract are available, the mock store can be replaced with Endee without code changes to the RAG pipeline.

---

##  Embeddings

For local development and reproducibility on **Python 3.11**, the project uses **TF-IDF embeddings** via `scikit-learn`.

Key points:

* Deterministic and lightweight
* No GPU or heavy ML dependencies
* Embedding layer is fully **pluggable**

In production, this can be replaced with:

* SentenceTransformers
* OpenAI embeddings
* Any neural embedding model compatible with Endee

---

##  API Design (FastAPI)

The RAG system is exposed via a **FastAPI REST endpoint**.

### Endpoint

```
POST /query
```

### Request

```json
{
  "question": "Explain the CAP theorem",
  "top_k": 2
}
```

### Response

```json
{
  "question": "Explain the CAP theorem",
  "answer": "...",
  "sources": [
    "CAP theorem states that a distributed system..."
  ]
}
```

FastAPI provides:

* Automatic request validation
* OpenAPI documentation
* Interactive Swagger UI at `/docs`

---

##  Running the Project Locally

### Prerequisites

* Python 3.11
* pip

### Setup

```bash
git clone <your-repo-url>
cd engineering-rag-assistant
pip install -r requirements.txt
```

### Run API

```bash
uvicorn main:app --app-dir backend --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

---

##  Limitations

* Endee runtime is not publicly distributable at the time of implementation, so live integration is designed but not executed.
* Neural embeddings are not used in local execution due to environment constraints.

These are **tooling limitations**, not architectural limitations.

---

##  Future Improvements

* Wire Endee server for production vector search
* Replace TF-IDF with neural embeddings
* Add authentication and rate limiting
* Deploy API publicly and link live endpoint
* Add frontend or agentic workflows

---

