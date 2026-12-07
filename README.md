# Enterprise Knowledge Assistant Lab

A hands-on lab for building a secure enterprise knowledge assistant with
document ingestion, permission-aware retrieval, conversational APIs, and
Jenkins-based delivery.

## Goal

An employee can ask a question and receive an answer grounded in approved
documents, with citations to the source material. The assistant must not
retrieve documents the employee is not allowed to access.

## Initial scope

- FastAPI backend and a simple web chat interface
- Local sample documents for the first ingestion workflow
- PostgreSQL with pgvector for document and embedding storage
- LangGraph workflow for retrieval and answer checking
- Python tests and evaluation examples
- Jenkins pipeline for GitHub pull-request validation

## Security rules for this lab

- Use fictional or public sample documents only.
- Keep API keys and passwords out of Git.
- Apply document access filters before sending retrieved text to an LLM.
- Run validation and planning on pull requests; deploy only after review.

## Planned stages

1. Local app skeleton and health endpoint
2. Document ingestion and indexing
3. Retrieval with citations and access controls
4. Agent workflow and evaluation
5. Source connectors, authentication, and observability
6. Jenkins CI and Kubernetes deployment

This is a learning project and does not use Cisco internal documents or systems.