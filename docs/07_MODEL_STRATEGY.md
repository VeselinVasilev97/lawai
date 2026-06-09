# 07 Model Strategy

## Your current hardware

- RAM: 32 GB
- GPU: RTX 5070 Ti 16 GB VRAM
- Storage: 2 TB NVMe

## Recommended model setup

### Embeddings

Default:

- BAAI/bge-m3

Reason:

- multilingual
- suitable for Bulgarian text
- supports dense retrieval
- widely used in RAG systems

### LLM for MVP

Recommended:

- Qwen 3 8B via Ollama

Fallback:

- Qwen 2.5 7B Instruct
- Mistral 7B Instruct

Avoid for your current machine:

- 30B+ models for daily development
- 70B models

They may run slowly or require heavy quantization/offloading.

## Temperature settings

For legal answers:

```text
temperature: 0.0–0.2
top_p: 0.8–0.95
```

## Model roles

Do not use one model for everything if avoidable.

### Embedding model
Used for semantic retrieval.

### LLM
Used for answer generation and optional metadata enrichment.

### Reranker
Can be added later to improve source selection.

## MVP approach

Start with:

```text
BGE-M3 embeddings
+
Qwen 3 8B through Ollama
+
Qdrant
```

This is enough to validate the product idea.

## Scaling model usage

The LLM should never read the whole corpus.

Correct flow:

```text
Question → retrieve 5–10 chunks → LLM reads only those chunks
```

Wrong flow:

```text
Question → send all documents to LLM
```
