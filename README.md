# Semantic RAG Assessment

## Setup

pip install -r requirements.txt

---

## Run Project

python main.py

---

## Run Tests

python -m pytest

---

## Features

- Local semantic embeddings
- FAISS vector search
- Mock Vertex AI SDK
- Query expansion
- Benchmark comparison
- Cosine similarity retrieval

---

## Retrieval Strategies

### Strategy A
Direct vector similarity search

### Strategy B
AI-enhanced query expansion before retrieval

---

## Architecture

Documents
→ Embeddings
→ Vector Store
→ Retrieval
→ Benchmarking