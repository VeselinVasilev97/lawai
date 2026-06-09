# 06 Metadata Schema

## Document table

```text
id
external_id
title
source
source_url
file_path
file_hash
document_type
language
court
court_level
case_number
decision_number
decision_date
ecli
legal_domain
ingestion_status
metadata_json
created_at
updated_at
```

## Chunk table

```text
id
document_id
chunk_index
text
text_hash
start_char
end_char
page_start
page_end
metadata_json
created_at
```

## Legal metadata JSON

```json
{
  "court": "ВКС",
  "court_level": "supreme",
  "decision_number": "...",
  "decision_date": "2024-01-15",
  "case_number": "...",
  "ecli": "ECLI:BG:...",
  "legal_domain": "civil_law",
  "cited_laws": ["ЗЗД", "ГПК"],
  "cited_articles": ["чл. 79 ЗЗД", "чл. 422 ГПК"],
  "cited_cases": [],
  "keywords": [],
  "summary": null,
  "confidence": {
    "court": 0.95,
    "decision_date": 0.90,
    "case_number": 0.80
  }
}
```

## Metadata extraction priority

1. Structured HTML/API data
2. First page of document
3. Full document regex
4. LLM extraction
5. Manual correction in admin UI

## Court level ranking

Suggested ranking:

```text
constitutional
supranational_eu
supranational_echr
supreme
appellate
regional
administrative
first_instance
unknown
```

## Why metadata matters

Metadata allows filtering and ranking:

```text
Find VKС practice after 2022 about чл. 422 ГПК.
```

Without metadata this becomes a blind search over millions of chunks.
