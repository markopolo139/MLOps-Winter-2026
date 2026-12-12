"""
Runs Bare LLM, System A (RAG), and System B (Search Agent) across all benchmark
questions in `questions.json` against the shared VulkanKnowledgeBase and Ollama server.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

HW4_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(HW4_DIR))

from src.llm_client import OllamaClient
from src.store import VulkanKnowledgeBase
from src.systems import run_agent, run_bare_llm, run_rag


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate Bare LLM vs RAG vs Agent on Vulkan QA")
    parser.add_argument("--questions", type=Path, default=HW4_DIR / "questions.json")
    parser.add_argument("--output", type=Path, default=HW4_DIR / "results" / "eval_results.json")
    parser.add_argument("--base-url", type=str, default=None)
    parser.add_argument("--model", type=str, default=None)
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--max-steps", type=int, default=10)
    parser.add_argument("--limit", type=int, default=0, help="Run only first N questions (0 = all)")
    parser.add_argument("--skip-bare", action="store_true", help="Skip Bare LLM baseline calls")
    args = parser.parse_args()

    llm = OllamaClient(base_url=args.base_url, model=args.model)
    conn = llm.check_connection()
    if not conn["reachable"]:
        raise ConnectionError(
            f"Cannot reach Ollama server at {conn['base_url']}: {conn.get('error')}"
        )
    if not conn["model_available"]:
        raise ValueError(
            f"Model '{conn['configured_model']}' not found on {conn['base_url']}. "
            f"Available models: {conn['models']}"
        )

    print(
        f"Connected to Ollama at {conn['base_url']} | model={llm.model} | "
        f"think={llm.think} | temperature={llm.temperature} | num_ctx={llm.num_ctx}",
        flush=True,
    )

    kb = VulkanKnowledgeBase()
    print(f"Loaded VulkanKnowledgeBase: {kb.stats}", flush=True)

    questions = json.loads(args.questions.read_text(encoding="utf-8"))
    if args.limit > 0:
        questions = questions[: args.limit]

    results: list[dict[str, Any]] = []
    totals = {
        "bare_tokens": 0,
        "bare_latency_sec": 0.0,
        "rag_tokens": 0,
        "rag_latency_sec": 0.0,
        "agent_tokens": 0,
        "agent_latency_sec": 0.0,
        "agent_model_calls": 0,
    }

    for idx, q in enumerate(questions, start=1):
        qid = q["id"]
        qtype = q["question_type"]
        qtext = q["question"]
        print(f"\n[{idx}/{len(questions)}] {qid} ({qtype}): {qtext}", flush=True)

        bare_dict = None
        if not args.skip_bare:
            bare_res = run_bare_llm(qtext, llm)
            bare_dict = bare_res.to_dict()
            totals["bare_tokens"] += bare_res.total_tokens
            totals["bare_latency_sec"] += bare_res.latency_sec
            print(
                f"  Bare  ({bare_res.latency_sec:.2f}s, {bare_res.total_tokens} tok): "
                f"{bare_res.answer[:120].replace(chr(10), ' ')}",
                flush=True,
            )

        rag_res = run_rag(qtext, kb, llm, top_k=args.top_k)
        totals["rag_tokens"] += rag_res.total_tokens
        totals["rag_latency_sec"] += rag_res.latency_sec
        print(
            f"  RAG   ({rag_res.latency_sec:.2f}s, {rag_res.total_tokens} tok, "
            f"docs={[c['doc_id'] for c in rag_res.retrieved_chunks]}): "
            f"{rag_res.answer[:120].replace(chr(10), ' ')}",
            flush=True,
        )

        agent_res = run_agent(qtext, kb, llm, max_steps=args.max_steps)
        totals["agent_tokens"] += agent_res.total_tokens
        totals["agent_latency_sec"] += agent_res.latency_sec
        totals["agent_model_calls"] += agent_res.model_calls
        print(
            f"  Agent ({agent_res.latency_sec:.2f}s, {agent_res.total_tokens} tok, "
            f"calls={agent_res.model_calls}): "
            f"{agent_res.answer[:120].replace(chr(10), ' ')}",
            flush=True,
        )

        results.append(
            {
                "id": qid,
                "question_type": qtype,
                "question": qtext,
                "reference_answer": q["reference_answer"],
                "source_docs": q["source_docs"],
                "bare_llm": bare_dict,
                "rag": rag_res.to_dict(),
                "agent": agent_res.to_dict(),
            }
        )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "metadata": {
            "evaluated_at_utc": datetime.now(timezone.utc).isoformat(),
            "ollama_base_url": llm.base_url,
            "model": llm.model,
            "think": llm.think,
            "temperature": llm.temperature,
            "num_ctx": llm.num_ctx,
            "rag_top_k": args.top_k,
            "agent_max_steps": args.max_steps,
            "kb_stats": kb.stats,
            "num_questions": len(results),
        },
        "totals": {
            "bare_tokens": totals["bare_tokens"],
            "bare_latency_sec": round(totals["bare_latency_sec"], 2),
            "rag_tokens": totals["rag_tokens"],
            "rag_latency_sec": round(totals["rag_latency_sec"], 2),
            "agent_tokens": totals["agent_tokens"],
            "agent_latency_sec": round(totals["agent_latency_sec"], 2),
            "agent_model_calls": totals["agent_model_calls"],
        },
        "results": results,
    }
    args.output.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nSaved evaluation results to {args.output}")
    print("Totals:", json.dumps(payload["totals"], indent=2))


if __name__ == "__main__":
    main()
