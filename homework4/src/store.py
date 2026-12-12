"""
Shared Vulkan Extensions knowledge base backing BOTH System A (RAG) and System B (Agent).

Ensures both systems query the exact same documents, chunks, BM25 view, and ChromaDB
vector index (`BAAI/bge-small-en-v1.5` cosine similarity).
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any

HW4_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = HW4_DIR / "data"
DOCS_DIR = DATA_DIR / "documents"
INDEX_JSON = DATA_DIR / "documents_index.json"
CHUNKS_PATH = DATA_DIR / "chunks.jsonl"
CHROMA_DIR = HW4_DIR / "chroma_db"
FASTEMBED_CACHE = HW4_DIR / ".fastembed_cache"

os.environ.setdefault("FASTEMBED_CACHE_PATH", str(FASTEMBED_CACHE))
if FASTEMBED_CACHE.exists():
    os.environ.setdefault("HF_HUB_OFFLINE", "1")

import chromadb
from fastembed import TextEmbedding
from rank_bm25 import BM25Okapi

EMBED_MODEL_NAME = "BAAI/bge-small-en-v1.5"
COLLECTION_NAME = "vulkan_extensions"
BGE_QUERY_PREFIX = "Represent this sentence for searching relevant passages: "

TOKEN_RE = re.compile(r"[A-Za-z0-9_]+")
IDENTIFIER_RE = re.compile(r"\b(?:VK_[A-Z0-9_]+|Vk[A-Za-z0-9_]+|vk[A-Z][A-Za-z0-9_]+)\b")


def tokenize_for_bm25(text: str) -> list[str]:
    """
    Identifier-preserving tokenizer: keeps full snake_case / CamelCase symbols
    AND emits underscore-split sub-tokens so both exact IDs and words match.
    """
    tokens: list[str] = []
    for raw in TOKEN_RE.findall(text):
        low = raw.lower()
        tokens.append(low)
        if "_" in low:
            for part in low.split("_"):
                if part:
                    tokens.append(part)
    return tokens


class VulkanKnowledgeBase:
    """Unified retrieval interface over the Vulkan Extensions Registry."""

    def __init__(self) -> None:
        if not INDEX_JSON.exists() or not CHUNKS_PATH.exists() or not CHROMA_DIR.exists():
            raise FileNotFoundError(
                "Corpus or index missing. Run `download_data.py` and `build_index.py` first."
            )

        self.documents_index: list[dict[str, Any]] = json.loads(
            INDEX_JSON.read_text(encoding="utf-8")
        )
        self.doc_lookup: dict[str, dict[str, Any]] = {
            rec["doc_id"].lower(): rec for rec in self.documents_index
        }

        self.chunks: list[dict[str, Any]] = []
        with open(CHUNKS_PATH, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    self.chunks.append(json.loads(line))

        bm25_corpus = [tokenize_for_bm25(c["text"]) for c in self.chunks]
        self.bm25 = BM25Okapi(bm25_corpus)

        self.embedder = TextEmbedding(model_name=EMBED_MODEL_NAME)
        self.chroma_client = chromadb.PersistentClient(path=str(CHROMA_DIR))
        self.collection = self.chroma_client.get_collection(name=COLLECTION_NAME)

    @property
    def stats(self) -> dict[str, Any]:
        return {
            "total_documents": len(self.documents_index),
            "total_chunks": len(self.chunks),
            "embed_model": EMBED_MODEL_NAME,
            "collection": COLLECTION_NAME,
        }

    def semantic_search(self, query: str, k: int = 5) -> list[dict[str, Any]]:
        """Runs vector similarity search over `vulkan_extensions` using BGE query prefix."""
        k = max(1, min(int(k), 20))
        prefixed_query = f"{BGE_QUERY_PREFIX}{query.strip()}"
        query_vec = next(self.embedder.embed([prefixed_query])).tolist()

        res = self.collection.query(
            query_embeddings=[query_vec],
            n_results=k,
            include=["documents", "metadatas", "distances"],
        )

        ids = res["ids"][0] if res.get("ids") else []
        docs = res["documents"][0] if res.get("documents") else []
        metas = res["metadatas"][0] if res.get("metadatas") else []
        dists = res["distances"][0] if res.get("distances") else []

        hits: list[dict[str, Any]] = []
        for cid, text, meta, dist in zip(ids, docs, metas, dists):
            hits.append(
                {
                    "chunk_id": cid,
                    "doc_id": meta.get("doc_id", ""),
                    "score": round(1.0 - float(dist), 4),
                    "metadata": meta,
                    "text": text,
                }
            )
        return hits

    def keyword_search(self, query: str, k: int = 8) -> list[dict[str, Any]]:
        """
        Combines exact identifier/substring matching with BM25 lexical scoring over
        the exact same chunks in `data/chunks.jsonl`.
        """
        k = max(1, min(int(k), 20))
        q_strip = query.strip()
        q_low = q_strip.lower()

        exact_identifiers = [m.lower() for m in IDENTIFIER_RE.findall(q_strip)]
        exact_numbers = re.findall(r"\b\d{1,4}\b", q_strip)

        bm25_tokens = tokenize_for_bm25(q_strip)
        bm25_scores = self.bm25.get_scores(bm25_tokens) if bm25_tokens else [0.0] * len(self.chunks)

        scored: list[tuple[float, str, int]] = []
        for idx, chunk in enumerate(self.chunks):
            text_low = chunk["text"].lower()
            exact_bonus = 0.0
            match_type = "bm25"

            if q_low and q_low in text_low:
                exact_bonus += 50.0
                match_type = "exact_substring"

            for ident in exact_identifiers:
                if ident in text_low:
                    exact_bonus += 40.0
                    match_type = "exact_identifier"

            for num in exact_numbers:
                if f"number: {num} " in text_low or f"extension number:** {num}" in text_low:
                    exact_bonus += 60.0
                    match_type = "exact_number"

            total_score = float(bm25_scores[idx]) + exact_bonus
            if total_score > 0.0:
                scored.append((total_score, match_type, idx))

        scored.sort(key=lambda item: item[0], reverse=True)
        results: list[dict[str, Any]] = []
        for total_score, match_type, idx in scored[:k]:
            chunk = self.chunks[idx]
            results.append(
                {
                    "chunk_id": chunk["chunk_id"],
                    "doc_id": chunk["doc_id"],
                    "match_type": match_type,
                    "score": round(total_score, 4),
                    "text": chunk["text"],
                }
            )
        return results

    def list_documents(
        self,
        prefix: str = "",
        author: str = "",
        depends_on: str = "",
        promoted_to: str = "",
        limit: int = 50,
    ) -> dict[str, Any]:
        """Lists extension documents matching optional prefix/author/dependency/promotion filters."""
        limit = max(1, min(int(limit), 200))
        p_low = prefix.strip().lower()
        a_low = author.strip().lower()
        d_low = depends_on.strip().lower()
        pr_low = promoted_to.strip().lower()

        matches: list[dict[str, Any]] = []
        for rec in self.documents_index:
            if p_low and not rec["doc_id"].lower().startswith(p_low):
                continue
            if a_low and rec["author"].lower() != a_low:
                continue
            if d_low and d_low not in rec["depends"].lower():
                continue
            if pr_low and pr_low not in rec["promotedto"].lower():
                continue
            matches.append(
                {
                    "doc_id": rec["doc_id"],
                    "number": rec["number"],
                    "author": rec["author"],
                    "type": rec["type"],
                    "depends": rec["depends"] or "None",
                    "promotedto": rec["promotedto"] or "None",
                    "deprecatedby": rec["deprecatedby"] or "None",
                }
            )

        return {
            "total_matches": len(matches),
            "showing": min(len(matches), limit),
            "documents": matches[:limit],
        }

    def read_document(
        self,
        doc_id: str,
        offset: int = 0,
        max_chars: int = 6000,
    ) -> dict[str, Any]:
        """Reads the full Markdown document for an extension (`doc_id`)."""
        key = doc_id.strip().lower()
        if key.endswith(".md"):
            key = key[:-3]

        rec = self.doc_lookup.get(key)
        if rec is None:
            suggestions = [
                r["doc_id"]
                for r in self.documents_index
                if key in r["doc_id"].lower()
            ][:10]
            return {
                "found": False,
                "doc_id": doc_id,
                "error": f"Document '{doc_id}' not found.",
                "suggestions": suggestions,
            }

        full_text = (HW4_DIR / rec["file"]).read_text(encoding="utf-8")
        offset = max(0, int(offset))
        max_chars = max(500, min(int(max_chars), 12000))
        slice_text = full_text[offset : offset + max_chars]
        return {
            "found": True,
            "doc_id": rec["doc_id"],
            "offset": offset,
            "returned_chars": len(slice_text),
            "total_chars": len(full_text),
            "truncated": (offset + len(slice_text)) < len(full_text),
            "content": slice_text,
        }
