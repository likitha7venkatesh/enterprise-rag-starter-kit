# Threat Model — Enterprise RAG Starter Kit

**Scope:** FastAPI endpoints (`/health`, `/ingest`, `/ask`), PII redaction guardrail (`app/guardrails.py`), and local persistent ChromaDB vector store (`app/store.py`).

## Key Threats & Mitigations (STRIDE)

| Threat Category | Risk | Current Mitigation | Planned Next Step |
| :--- | :--- | :--- | :--- |
| **Information Disclosure** | Sensitive PII (e.g., emails) submitted to `/ingest` or `/ask` gets stored in the vector DB or logged. | `redact_pii()` scrubs sensitive patterns before chunking, embedding, and search. | Expand regex/NER coverage for phone numbers, national IDs, and API keys. |
| **Denial of Service (DoS)** | Oversized text payloads or excessive requests slow down or exhaust CPU/memory. | Pydantic validates required fields and `top_k` bounds (`1–10`). | Add max input length limits and API rate limiting. |
| **Tampering / Supply Chain** | Vulnerable third-party Python packages introduce known CVEs. | Automated `pip-audit` dependency scan runs on every push/PR in GitHub Actions. | Pin exact package versions in `requirements.txt` and enable Dependabot. |
| **Code & Secret Exposure** | Insecure coding patterns or hardcoded tokens accidentally committed to Git. | Automated `Bandit` (SAST) and `Gitleaks` (secret scan) run in `.github/workflows/security-ci.yml`. | Add pre-commit hooks locally to catch issues before push. |
| **Spoofing / Broken Access Control** | Any caller with network access can invoke `/ingest` or `/ask`. | Localhost binding during development; documented as non-production starter kit. | Add API key / OAuth2 authentication and role-based access control (RBAC). |

## Residual Risk
This starter kit is designed for local development and educational demonstration. Before deploying to a shared or production environment, authentication, TLS, rate limiting, and hardened container/Kubernetes policies should be enforced.
