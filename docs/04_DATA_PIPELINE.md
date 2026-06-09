# 04 Data Pipeline

## Pipeline overview

```text
File upload/import
  ↓
Raw file storage
  ↓
Text extraction
  ↓
Text cleaning
  ↓
Metadata extraction
  ↓
Chunking
  ↓
Database storage
  ↓
Embedding generation
  ↓
Vector indexing
```

## Supported input types for MVP

- PDF
- TXT

Future:
- HTML
- DOCX
- XML
- JSON exports from public institutions

## Text extraction

### PDF
Use PyMuPDF first. It is fast and reliable for text-based PDFs.

### OCR
Do not implement OCR in Stage 1 unless needed.

Add OCR later with:
- Tesseract
- PaddleOCR
- cloud OCR provider if accuracy becomes critical

OCR should be conditional:

```text
If extracted text length < threshold → run OCR
else → skip OCR
```

## Text cleaning

Implement:
- whitespace normalization
- page number removal where safe
- repeated header/footer detection
- broken line repair
- removal of control characters

Do not over-clean legal text. Legal formatting can be meaningful.

## Chunking

Stage 1 default:

- chunk size: 1000 characters
- overlap: 200 characters

Future improved strategy:

- paragraph-aware chunking
- legal section-aware chunking
- split by motives, dispositive part, facts, legal reasoning

## Metadata extraction

Use layered extraction:

1. HTML metadata if available
2. PDF first page regex
3. Full text regex
4. LLM enrichment later

## Batch ingestion

For MVP:
- synchronous upload is fine for a few documents

For scale:
- background job queue
- ingestion status table
- resumable ingestion
- batch embedding
- failed document retry

## Data quality checks

Each ingested document should have:

- text length
- page count
- language guess
- extraction method
- metadata completeness score
- duplicate hash
- ingestion status
