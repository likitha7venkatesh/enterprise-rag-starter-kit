from typing import Optional

from fastapi import FastAPI
from pydantic import BaseModel, Field

from app.guardrails import redact_pii
from app.store import add_document, get_total_chunks, search_documents

app = FastAPI(title="Enterprise RAG Starter Kit")


class IngestRequest(BaseModel):
    text: str = Field(..., min_length=1, description="Raw document text to sanitize and index")
    source: Optional[str] = Field("manual_ingest", description="Optional document source name or ID")


class AskRequest(BaseModel):
    question: str = Field(..., min_length=1, description="User question")
    top_k: int = Field(3, ge=1, le=10, description="Number of relevant chunks to retrieve")


@app.get("/health")
def health_check():
    return {"status": "ok", "indexed_chunks": get_total_chunks()}


@app.post("/ingest")
def ingest_document(req: IngestRequest):
    sanitized_text = redact_pii(req.text)
    chunks_added = add_document(sanitized_text, source=req.source or "manual_ingest")
    return {
        "message": "Document sanitized, chunked, embedded, and indexed.",
        "sanitized_preview": sanitized_text[:200],
        "chunks_added": chunks_added,
        "total_chunks": get_total_chunks(),
    }


@app.post("/ask")
def ask_question(req: AskRequest):
    sanitized_question = redact_pii(req.question)
    matches = search_documents(sanitized_question, top_k=req.top_k)

    return {
        "question_sanitized": sanitized_question,
        "retrieved_chunks": matches,
        "note": "Connect your enterprise LLM provider (e.g., Azure OpenAI or local Ollama) to synthesize the final answer from retrieved_chunks.",
    }