# 08 Evaluation

## Why evaluation matters

A legal AI system is only useful if it can be trusted. Accuracy should be measured, not guessed.

## Golden test set

Create 50–200 legal questions with expected source documents.

Each test case should include:

```json
{
  "question": "...",
  "expected_documents": ["doc_1", "doc_2"],
  "expected_legal_articles": ["чл. ..."],
  "must_not_say": ["..."],
  "notes": "..."
}
```

## Retrieval metrics

Measure:

- Recall@5
- Recall@10
- MRR
- whether top retrieved chunks contain the answer

## Answer metrics

Measure:

- citation correctness
- source faithfulness
- legal completeness
- refusal correctness
- hallucination rate

## Manual review categories

Each answer should be labeled:

```text
Correct
Mostly correct
Incomplete
Unsupported
Hallucinated
Dangerous
```

## Required guardrail tests

Test that the system refuses when:

- no relevant source exists
- the user asks for a guaranteed legal outcome
- retrieved sources contradict each other
- the question requires facts not supplied by the user

## MVP quality target

Before showing to external users:

- 80%+ retrieval success on test set
- 90%+ answers with valid citations
- near-zero invented case numbers or law articles
