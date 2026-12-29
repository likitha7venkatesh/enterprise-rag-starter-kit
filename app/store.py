import uuid
from typing import Dict, List

import chromadb
from chromadb.utils import embedding_functions

# Persistent local vector database stored in ./chroma_db
client = chromadb.PersistentClient(path="./chroma_db")

# Lightweight local embedding model (runs on CPU)
embed_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

collection = client.get_or_create_collection(
    name="enterprise_kb",
    embedding_function=embed_fn,
)


def chunk_text(text: str, chunk_size: int = 400, overlap: int = 50) -> List[str]:
    """Splits long text into overlapping chunks for better retrieval."""
    words = text.split()
    if len(words) <= chunk_size:
        return [text]

    chunks: List[str] = []
    start = 0
    while start < len(words):
        end = start + chunk_size
        chunks.append(" ".join(words[start:end]))
        start += chunk_size - overlap
    return chunks


def add_document(sanitized_text: str, source: str = "manual_ingest") -> int:
    """Chunks, embeds, and persists a sanitized document in ChromaDB."""
    chunks = chunk_text(sanitized_text)
    ids = [str(uuid.uuid4()) for _ in chunks]
    metadatas = [{"source": source, "chunk_index": i} for i in range(len(chunks))]

    collection.add(
        documents=chunks,
        ids=ids,
        metadatas=metadatas,
    )
    return len(chunks)


def search_documents(query: str, top_k: int = 3) -> List[Dict]:
    """Runs semantic similarity search and returns top matching chunks."""
    total = collection.count()
    if total == 0:
        return []

    results = collection.query(
        query_texts=[query],
        n_results=min(top_k, total),
    )

    matches: List[Dict] = []
    docs = results.get("documents", [[]])[0]
    metas = results.get("metadatas", [[]])[0]
    distances = results.get("distances", [[]])[0]

    for doc, meta, dist in zip(docs, metas, distances):
        matches.append(
            {
                "content": doc,
                "source": meta.get("source", "unknown"),
                "chunk_index": meta.get("chunk_index", 0),
                "distance": round(float(dist), 4),
            }
        )
    return matches


def get_total_chunks() -> int:
    """Returns the total number of indexed chunks in the vector store."""
    return collection.count()