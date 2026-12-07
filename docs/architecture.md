# Architecture

## First version

The first version runs locally with fictional sample documents. It does not
connect to Cisco, SharePoint, Confluence, or other private systems.

```mermaid
flowchart LR
    U[Employee] --> UI[React chat UI]
    UI --> API[FastAPI]
    API --> AUTH[User identity and groups]
    API --> AGENT[LangGraph workflow]
    AGENT --> RETRIEVER[Permission-aware retrieval]
    RETRIEVER --> DB[(PostgreSQL + pgvector)]
    AGENT --> LLM[LLM provider adapter]
    AGENT --> API
    API --> UI

    DOCS[Sample documents] --> INGEST[Ingestion worker]
    INGEST --> DB

## Components

- **React chat UI:** sends questions and displays answers with citations.
- **FastAPI:** exposes chat and health endpoints.
- **LangGraph workflow:** coordinates retrieval and answer checks.
- **Ingestion worker:** extracts, chunks, and indexes approved documents.
- **PostgreSQL and pgvector:** stores document metadata, access labels, chunks,
  and embeddings.
- **LLM provider adapter:** keeps model-provider details outside the workflow.

## Access-control rule

Every document has an access label. Retrieval must filter documents using the
current user's allowed groups **before** sending document text to the LLM.
Tests will verify that one user cannot retrieve another group's restricted
documents.

## Request flow
1. The user submits a question in the chat UI.
2. FastAPI identifies the user and their allowed groups.
3. The workflow searches only documents those groups may access.
4. The answer includes citations to retrieved documents.
5. The API returns the answer to the UI.

## Delivery flow

1. Create a feature branch in Git.
2. Push it to GitHub and open a pull request.
3. Jenkins runs formatting, tests, security checks, and evaluation checks.
4. Review and merge the pull request.
5. Deploy only through an approved pipeline.

## Later extensions

- Microsoft Graph and SharePoint incremental ingestion
- Confluence connector
- OIDC authentication and Okta group mapping
- Webex conversational interface
- OpenTelemetry traces and LLM evaluation
- Kubernetes deployment, followed by an AWS deployment