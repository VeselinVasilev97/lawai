# 05 RAG Pipeline

## Goal

Generate legally useful answers grounded in retrieved documents.

## Query flow

```text
User question
  ↓
Question normalization
  ↓
Optional legal domain classification
  ↓
Embedding generation
  ↓
Vector retrieval
  ↓
Optional keyword/hybrid retrieval
  ↓
Reranking
  ↓
Context building
  ↓
LLM answer generation
  ↓
Citation verification
  ↓
Final answer
```

## Retrieval settings for MVP

- top_k initial retrieval: 20
- reranked chunks: 5–10
- max context characters: configurable, default 12,000–20,000

## Answer policy

The model must:

- answer only from supplied sources
- never invent laws or court decisions
- cite supporting chunks
- state uncertainty
- refuse if information is insufficient
- distinguish between legal information and legal advice

## Legal system prompt

```text
You are a Bulgarian legal research assistant.

You must answer only using the provided legal sources.
Do not invent laws, court decisions, facts, citations, dates, courts, or case numbers.
If the provided sources are insufficient, say so clearly.
If there is conflicting authority, identify the conflict.
Always cite the exact sources used.
Prefer higher-authority courts when ranking legal importance.
Do not present the answer as personal legal advice.
```

## Citation format

Every source should include:

- document id
- title
- court
- decision date
- case number
- chunk id
- excerpt

Example:

```json
{
  "answer": "...",
  "sources": [
    {
      "document_id": "doc_123",
      "title": "Решение № 123/2024",
      "court": "ВКС",
      "case_number": "...",
      "chunk_id": "chunk_456",
      "excerpt": "..."
    }
  ]
}
```

## Hallucination controls

Implement these before trusting the system:

1. Citation required for every substantive claim.
2. Source excerpt must contain supporting text.
3. If answer has no citations, mark it invalid.
4. If retrieved chunks are low-score, refuse or ask for more context.
5. Keep generation temperature low.

## Future improvements

- Hybrid search with OpenSearch/BM25
- Citation graph
- Law version checker
- Court hierarchy ranking
- Contradictory practice detection
- Legal issue classifier
