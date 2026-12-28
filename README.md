# Enterprise RAG Starter Kit

A lightweight, guardrail-ready FastAPI starter kit for Retrieval-Augmented Generation (RAG) workflows. Built to demonstrate clean API architecture, automated PII redaction, and continuous integration.

## Features
- **PII Guardrails:** Automatically redacts emails, personal IDs, and phone numbers on ingestion and query (`app/guardrails.py`).
- **FastAPI Backend:** Ready-to-extend `/health`, `/ingest`, and `/ask` endpoints (`app/main.py`).
- **Automated Testing & CI:** Pytest test suite (`tests/test_api.py`) run automatically via GitHub Actions on every push and pull request.

## Structure
```text
enterprise-rag-starter-kit/
├── .github/workflows/ci.yml
├── app/
│   ├── __init__.py
│   ├── guardrails.py
│   └── main.py
├── tests/
│   └── test_api.py
└── requirements.txt
