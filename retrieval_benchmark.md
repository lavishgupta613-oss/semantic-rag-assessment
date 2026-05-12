# Retrieval Benchmark Report

## Objective

The objective of this benchmark is to compare:

1. Raw Vector Search
2. AI-Enhanced Retrieval using Query Expansion

---

# Embedding Model

Sentence Transformers:
all-MiniLM-L6-v2

This model simulates Vertex AI textembedding-gecko.

---

# Similarity Metric Choice

Cosine similarity was selected because semantic
embeddings are direction-based rather than magnitude-based.

FAISS IndexFlatIP with normalized vectors approximates
cosine similarity effectively.

Euclidean distance is less suitable because vector magnitude
can distort semantic similarity.

---

# Benchmark Results

## Query 1

Input: 
How does the system handle peak load?

### Strategy A - Raw Vector Search:

1. Load balancers distribute incoming traffic evenly across service instances to prevent bottlenecks and improve availability during heavy request spikes.

2. The platform uses horizontal autoscaling to manage peak traffic loads. When CPU utilization exceeds 70%, Kubernetes HPA provisions additional instances automatically.

3. The system uses Redis caching to reduce database load and improve response times for frequently requested resources.

### Strategy B - AI Enhanced Retrieval:

1. The platform uses horizontal autoscaling to manage peak traffic loads. When CPU utilization exceeds 70%, Kubernetes HPA provisions additional instances automatically.

2. Container orchestration with Kubernetes enables automated deployment, scaling, and self-healing of microservices.

3. Load balancers distribute incoming traffic evenly across service instances to prevent bottlenecks and improve availability during heavy request spikes.

Observation:
Strategy A retrieved generally relevant infrastructure documents, while
Strategy B returned more precise results related to autoscaling and
traffic management due to semantic query expansion.

---

## Query 2

Input:
How is downtime prevented?


### Strategy A - Raw Vector Search:

1. Circuit breakers prevent cascading failures between microservices by temporarily blocking requests to failing services.

2. The application uses active-active replication across multiple regions to minimize downtime and improve disaster recovery capabilities.

3. Message queues decouple asynchronous services and improve reliability during high-throughput operations.

### Strategy B - AI Enhanced Retrieval:

1. The application uses active-active replication across multiple regions to minimize downtime and improve disaster recovery capabilities.

2. Database read replicas improve scalability by distributing read-heavy workloads across multiple database instances.

3. Message queues decouple asynchronous services and improve reliability during high-throughput operations.

Observation:
Strategy B improved retrieval relevance by adding terms related to
redundancy, replication, and fault tolerance, resulting in more accurate
downtime-related matches.

---


## Query 3

Input:
How are requests routed efficiently?

### Strategy A - Raw Vector Search:

1. An API gateway handles authentication, request routing, and rate limiting for external client requests.

2. Load balancers distribute incoming traffic evenly across service instances to prevent bottlenecks and improve availability during heavy request spikes.

3. The system uses Redis caching to reduce database load and improve response times for frequently requested resources.

### Strategy B - AI Enhanced Retrieval:

1. An API gateway handles authentication, request routing, and rate limiting for external client requests.

2. Load balancers distribute incoming traffic evenly across service instances to prevent bottlenecks and improve availability during heavy request spikes.

3. The platform uses horizontal autoscaling to manage peak traffic loads. When CPU utilization exceeds 70%, Kubernetes HPA provisions additional instances automatically.

Observation:
Both strategies retrieved routing-related documents, but Strategy B
provided broader contextual matches by expanding the query with
traffic distribution and scalability terms.

---


# Production Migration to Vertex AI

## Embeddings

Replace local sentence-transformers with:

Vertex AI textembedding-gecko

## Vector Database

Replace FAISS with:

Vertex AI Matching Engine

## Additional Production Improvements

- ANN indexing
- Metadata filtering
- Hybrid BM25 + Vector Search
- Reranking models
- Embedding versioning
- Retrieval monitoring
- Query caching