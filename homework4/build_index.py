"""
Builds the canonical chunk dataset (`data/chunks.jsonl`) and local persistent
ChromaDB vector index (`chroma_db/`) using `BAAI/bge-small-en-v1.5` via fastembed.
Both System A (RAG) and System B (Agent) share this exact corpus, chunks, and index.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import time
from pathlib import Path
from typing import Any

HW4_DIR = Path(__file__).resolve().parent
DATA_DIR = HW4_DIR / "data"
INDEX_JSON = DATA_DIR / "documents_index.json"
CHUNKS_PATH = DATA_DIR / "chunks.jsonl"
CHROMA_DIR = HW4_DIR / "chroma_db"
FASTEMBED_CACHE = HW4_DIR / ".fastembed_cache"

os.environ.setdefault("FASTEMBED_CACHE_PATH", str(FASTEMBED_CACHE))

import chromadb
from fastembed import TextEmbedding

EMBED_MODEL_NAME = "BAAI/bge-small-en-v1.5"
COLLECTION_NAME = "vulkan_extensions"


def split_text_into_chunks(
    text: str,
    header: str,
    max_words: int = 200,
    max_chars: int = 1400,
    overlap_words: int = 40,
) -> list[str]:
    """
    Splits document text into overlapping chunks respecting paragraph boundaries
    and staying comfortably within BGE's 512-token context window.
    """
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    body_chunks: list[str] = []
    current_parts: list[str] = []
    current_words = 0
    current_chars = 0

    def flush_chunk() -> None:
        if current_parts:
            body_chunks.append("\n\n".join(current_parts))

    for para in paragraphs:
        p_words = para.split()
        # Handle oversized single paragraph (e.g. long comma-separated list of enums/types)
        if len(p_words) > max_words or len(para) > max_chars:
            flush_chunk()
            current_parts = []
            current_words = 0
            current_chars = 0

            start = 0
            while start < len(p_words):
                end = min(start + max_words, len(p_words))
                slice_text = " ".join(p_words[start:end])
                while len(slice_text) > max_chars and end > start + 10:
                    end -= 10
                    slice_text = " ".join(p_words[start:end])
                body_chunks.append(slice_text)
                if end >= len(p_words):
                    break
                start = max(start + 1, end - overlap_words)
            continue

        would_exceed = (
            current_parts
            and (
                current_words + len(p_words) > max_words
                or current_chars + len(para) + 2 > max_chars
            )
        )
        if would_exceed:
            flush_chunk()
            # Carry overlap words from the tail of the previous chunk
            prev_words = body_chunks[-1].split()
            overlap = " ".join(prev_words[-overlap_words:]) if overlap_words > 0 else ""
            current_parts = [overlap] if overlap else []
            current_words = len(overlap.split()) if overlap else 0
            current_chars = len(overlap)

        current_parts.append(para)
        current_words += len(p_words)
        current_chars += len(para) + 2

    flush_chunk()
    if not body_chunks:
        body_chunks = [text.strip()]

    return [f"{header}\n{body}" for body in body_chunks]


def create_all_chunks(
    max_words: int = 200,
    max_chars: int = 1400,
    overlap_words: int = 40,
) -> list[dict[str, Any]]:
    """Generates and persists `data/chunks.jsonl` from `data/documents_index.json`."""
    if not INDEX_JSON.exists():
        raise FileNotFoundError(
            f"{INDEX_JSON} not found. Run `python download_data.py` first."
        )

    docs_index = json.loads(INDEX_JSON.read_text(encoding="utf-8"))
    chunks: list[dict[str, Any]] = []

    for rec in docs_index:
        doc_id = rec["doc_id"]
        doc_path = HW4_DIR / rec["file"]
        text = doc_path.read_text(encoding="utf-8")

        header = (
            f"[Extension: {doc_id} | "
            f"Number: {rec['number'] if rec['number'] is not None else 'N/A'} | "
            f"Author: {rec['author'] or 'N/A'} | "
            f"Type: {rec['type'] or 'N/A'}]"
        )
        split_texts = split_text_into_chunks(
            text=text,
            header=header,
            max_words=max_words,
            max_chars=max_chars,
            overlap_words=overlap_words,
        )

        for idx, chunk_text in enumerate(split_texts):
            chunks.append(
                {
                    "chunk_id": f"{doc_id}::chunk_{idx:03d}",
                    "doc_id": doc_id,
                    "chunk_index": idx,
                    "number": rec["number"] if rec["number"] is not None else -1,
                    "author": rec["author"] or "",
                    "type": rec["type"] or "",
                    "depends": rec["depends"] or "",
                    "promotedto": rec["promotedto"] or "",
                    "words": len(chunk_text.split()),
                    "text": chunk_text,
                }
            )

    with open(CHUNKS_PATH, "w", encoding="utf-8") as f:
        for c in chunks:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")

    return chunks


def build_chroma_index(chunks: list[dict[str, Any]], batch_size: int = 64) -> float:
    """Embeds all chunks with BAAI/bge-small-en-v1.5 and stores them in ChromaDB."""
    FASTEMBED_CACHE.mkdir(parents=True, exist_ok=True)
    if CHROMA_DIR.exists():
        shutil.rmtree(CHROMA_DIR)
    CHROMA_DIR.mkdir(parents=True, exist_ok=True)

    t0 = time.perf_counter()
    embedder = TextEmbedding(model_name=EMBED_MODEL_NAME)
    texts = [c["text"] for c in chunks]

    print(f"Embedding {len(texts)} chunks with {EMBED_MODEL_NAME} ...", flush=True)
    embeddings = [vec.tolist() for vec in embedder.embed(texts, batch_size=batch_size)]

    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    collection = client.create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
    )

    upsert_batch = 250
    for start in range(0, len(chunks), upsert_batch):
        batch = chunks[start : start + upsert_batch]
        collection.add(
            ids=[c["chunk_id"] for c in batch],
            embeddings=embeddings[start : start + upsert_batch],
            documents=[c["text"] for c in batch],
            metadatas=[
                {
                    "doc_id": c["doc_id"],
                    "chunk_index": c["chunk_index"],
                    "number": c["number"],
                    "author": c["author"],
                    "type": c["type"],
                }
                for c in batch
            ],
        )

    return time.perf_counter() - t0


def main() -> None:
    parser = argparse.ArgumentParser(description="Chunk Vulkan docs and build ChromaDB index")
    parser.add_argument("--max-words", type=int, default=200)
    parser.add_argument("--max-chars", type=int, default=1400)
    parser.add_argument("--overlap-words", type=int, default=40)
    parser.add_argument("--batch-size", type=int, default=64)
    args = parser.parse_args()

    chunks = create_all_chunks(
        max_words=args.max_words,
        max_chars=args.max_chars,
        overlap_words=args.overlap_words,
    )
    elapsed = build_chroma_index(chunks, batch_size=args.batch_size)

    avg_words = sum(c["words"] for c in chunks) / len(chunks) if chunks else 0.0
    unique_docs = len({c["doc_id"] for c in chunks})
    print(
        f"\nIndex built in {elapsed:.2f}s:\n"
        f"  Documents : {unique_docs}\n"
        f"  Chunks    : {len(chunks)} (avg {avg_words:.1f} words/chunk)\n"
        f"  Embedder  : {EMBED_MODEL_NAME}\n"
        f"  ChromaDB  : {CHROMA_DIR} (collection={COLLECTION_NAME})"
    )


if __name__ == "__main__":
    main()
