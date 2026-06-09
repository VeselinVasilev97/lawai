# 01 Product Vision

## Goal

Build a Bulgarian Legal AI research assistant that helps users search, understand, and reason over Bulgarian legal documents and court practice.

The system should not behave like a generic chatbot. It should behave like a source-grounded legal research tool.

## Target users

- Lawyers
- Legal researchers
- In-house legal teams
- Municipal and public-sector legal departments
- Business owners who need legal orientation

## Core user flow

1. User uploads or imports legal documents.
2. System extracts text and metadata.
3. System indexes the documents for keyword and semantic search.
4. User asks a legal question.
5. System retrieves relevant legal passages.
6. LLM generates an answer only from the retrieved passages.
7. User receives an answer with citations and excerpts.

## Non-goals for MVP

Do not build these in Stage 1:

- Full APIS/Lakorda replacement
- 10 million document scale
- User billing
- Fine-tuned legal model
- Full law versioning
- Full knowledge graph
- Complex frontend
- Multi-tenant SaaS

## MVP success criteria

Stage 1 is successful when:

- 1,000 to 10,000 PDFs/TXTs can be ingested locally.
- A user can ask a question and receive an answer with citations.
- The system refuses to answer when evidence is insufficient.
- Basic metadata is extracted automatically.
- The system can be extended without rewriting the architecture.

## Long-term vision

The long-term platform should support:

- Bulgarian court practice corpus
- Bulgarian legislation corpus
- Historical law versions
- Citation graph between cases and laws
- Court hierarchy ranking
- Contradictory practice detection
- Legal issue classification
- Human review workflows
- SaaS deployment
