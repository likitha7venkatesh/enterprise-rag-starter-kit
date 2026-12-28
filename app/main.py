from app.guardrails import redact_pii
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Enterprise RAG Starter Kit", version="1.0.0")
KNOWLEDGE_BASE: list[str] = []


class IngestRequest(BaseModel):
  text: str


class AskRequest(BaseModel):
  question: str


@app.get("/health")
def health_check():
  return {"status": "ok", "documents_indexed": len(KNOWLEDGE_BASE)}


@app.post("/ingest")
def ingest_document(payload: IngestRequest):
  if not payload.text.strip():
    raise HTTPException(
        status_code=400, detail="Document text cannot be empty."
    )
  sanitized = redact_pii(payload.text)
  KNOWLEDGE_BASE.append(sanitized)
  return {
      "message": "Document sanitized and indexed.",
      "sanitized_preview": sanitized,
      "total_documents": len(KNOWLEDGE_BASE),
  }


@app.post("/ask")
def ask_question(payload: AskRequest):
  if not KNOWLEDGE_BASE:
    return {"answer": "No documents indexed yet. Use /ingest first."}
  safe_q = redact_pii(payload.question)
  words = set(safe_q.lower().split())
  best_doc = max(
      KNOWLEDGE_BASE, key=lambda d: len(words.intersection(d.lower().split()))
  )
  return {
      "question_sanitized": safe_q,
      "retrieved_context": best_doc,
      "note": (
          "Connect your enterprise LLM provider via environment variables to"
          " synthesize the final answer."
      ),
  }
