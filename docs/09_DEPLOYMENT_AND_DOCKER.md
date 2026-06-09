# 09 Deployment and Docker

## Do you need Docker for the first local MVP?

No. You can run everything directly on your machine:

```text
Python + FastAPI + SQLite + Ollama + Qdrant local mode
```

## Why include Docker anyway?

Docker is useful after the MVP because it makes the project reproducible and easier to deploy.

Use Docker when:

- you add PostgreSQL
- you run Qdrant server instead of local mode
- you add OpenSearch
- you deploy to a VPS
- another developer joins
- you want consistent environments

## Recommended development modes

### Mode A — Simplest local mode

```text
FastAPI directly on host
SQLite file database
Qdrant local mode
Ollama installed on host
```

Best for Stage 1.

### Mode B — Hybrid local mode

```text
FastAPI directly on host
PostgreSQL in Docker
Qdrant in Docker
Ollama on host
```

Best for Stage 3–5.

### Mode C — Full Docker mode

```text
FastAPI container
PostgreSQL container
Qdrant container
OpenSearch container later
Ollama on host or separate GPU server
```

Best for deployment.

## Important GPU note

For your local machine, keep Ollama on the host at first. GPU passthrough into Docker can be extra complexity.

## Docker Compose services for future

- api
- postgres
- qdrant
- opensearch later
- worker later

## Backup strategy

Back up:

- raw documents
- database
- Qdrant storage
- environment config

Do not rely only on vector DB storage. Raw documents and SQL metadata are the source of truth.
