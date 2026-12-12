"""
Generates evaluation comparison plots from `results/graded_results.json`:
  - `plots/accuracy_comparison.png`: Overall & per-category accuracy (Bare LLM vs RAG vs Agent)
  - `plots/tokens_and_latency.png`: Per-question tokens & latency (RAG vs Agent)
"""

from __future__ import annotations

import json
import os
from collections import defaultdict
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", "/tmp/mplconfig")

import matplotlib.pyplot as plt
import numpy as np

HW4_DIR = Path(__file__).resolve().parent
GRADED_PATH = HW4_DIR / "results" / "graded_results.json"
PLOTS_DIR = HW4_DIR / "plots"

GRADE_TO_SCORE = {"✅": 1.0, "⚠️": 0.5, "❌": 0.0}


def generate_plots(graded_path: Path = GRADED_PATH) -> list[str]:
    data = json.loads(graded_path.read_text(encoding="utf-8"))
    rows = data["rows"]
    PLOTS_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Accuracy overall + by category
    categories = ["simple_lookup", "multi_hop", "exact_match", "aggregation", "not_in_source"]
    cat_labels = ["Simple\nLookup", "Multi-Hop", "Exact\nMatch", "Aggregation", "Not in\nSource", "Overall"]

    bare_scores_by_cat: dict[str, list[float]] = defaultdict(list)
    rag_scores_by_cat: dict[str, list[float]] = defaultdict(list)
    agent_scores_by_cat: dict[str, list[float]] = defaultdict(list)

    for r in rows:
        qt = r["question_type"]
        bare_scores_by_cat[qt].append(GRADE_TO_SCORE[r["bare_grade"]])
        rag_scores_by_cat[qt].append(GRADE_TO_SCORE[r["rag_grade"]])
        agent_scores_by_cat[qt].append(GRADE_TO_SCORE[r["agent_grade"]])

    def mean_pct(vals: list[float]) -> float:
        return (sum(vals) / len(vals) * 100.0) if vals else 0.0

    bare_vals = [mean_pct(bare_scores_by_cat[c]) for c in categories] + [
        mean_pct([GRADE_TO_SCORE[r["bare_grade"]] for r in rows])
    ]
    rag_vals = [mean_pct(rag_scores_by_cat[c]) for c in categories] + [
        mean_pct([GRADE_TO_SCORE[r["rag_grade"]] for r in rows])
    ]
    agent_vals = [mean_pct(agent_scores_by_cat[c]) for c in categories] + [
        mean_pct([GRADE_TO_SCORE[r["agent_grade"]] for r in rows])
    ]

    x = np.arange(len(cat_labels))
    w = 0.26
    fig, ax = plt.subplots(figsize=(10.5, 5.0))
    b1 = ax.bar(x - w, bare_vals, w, label="Bare LLM (No Retrieval)", color="#9AA5B1")
    b2 = ax.bar(x, rag_vals, w, label="System A: Classic RAG (top-5)", color="#4C78A8")
    b3 = ax.bar(x + w, agent_vals, w, label="System B: Search Agent", color="#1FBF75")

    ax.set_title("Accuracy by Question Type (Correct=1.0, Partial=0.5, Incorrect=0.0)", fontsize=13, pad=26)
    ax.set_ylabel("Score [%]", fontsize=11)
    ax.set_ylim(0, 114)
    ax.set_xticks(x)
    ax.set_xticklabels(cat_labels, fontsize=10)
    ax.grid(axis="y", linestyle=":", alpha=0.6)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.09), ncol=3, frameon=False)

    for bar in list(b1) + list(b2) + list(b3):
        h = bar.get_height()
        ax.annotate(
            f"{h:.0f}%",
            xy=(bar.get_x() + bar.get_width() / 2, h),
            xytext=(0, 3),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=8,
        )

    plt.tight_layout()
    acc_path = PLOTS_DIR / "accuracy_comparison.png"
    plt.savefig(acc_path, dpi=200)
    plt.close()

    # 2. Tokens and Latency per question (RAG vs Agent)
    qids = [r["id"] for r in rows]
    rag_toks = [r["rag_tokens"] for r in rows]
    agent_toks = [r["agent_tokens"] for r in rows]
    rag_lat = [r["rag_latency_sec"] for r in rows]
    agent_lat = [r["agent_latency_sec"] for r in rows]

    qx = np.arange(len(qids))
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.8))

    axes[0].bar(qx - 0.18, rag_toks, 0.36, label="RAG", color="#4C78A8")
    axes[0].bar(qx + 0.18, agent_toks, 0.36, label="Agent", color="#1FBF75")
    axes[0].set_title("Total Tokens per Question (RAG vs. Agent)", fontsize=12)
    axes[0].set_xlabel("Question ID", fontsize=10)
    axes[0].set_ylabel("Tokens (prompt + completion)", fontsize=10)
    axes[0].set_xticks(qx)
    axes[0].set_xticklabels(qids, fontsize=9)
    axes[0].grid(axis="y", linestyle=":", alpha=0.6)
    axes[0].legend()

    axes[1].bar(qx - 0.18, rag_lat, 0.36, label="RAG", color="#4C78A8")
    axes[1].bar(qx + 0.18, agent_lat, 0.36, label="Agent", color="#1FBF75")
    axes[1].set_title("End-to-End Latency per Question (RAG vs. Agent)", fontsize=12)
    axes[1].set_xlabel("Question ID", fontsize=10)
    axes[1].set_ylabel("Latency [s]", fontsize=10)
    axes[1].set_xticks(qx)
    axes[1].set_xticklabels(qids, fontsize=9)
    axes[1].grid(axis="y", linestyle=":", alpha=0.6)
    axes[1].legend()

    plt.tight_layout()
    cost_path = PLOTS_DIR / "tokens_and_latency.png"
    plt.savefig(cost_path, dpi=200)
    plt.close()

    return [str(acc_path), str(cost_path)]


if __name__ == "__main__":
    paths = generate_plots()
    print("Generated plots:", paths)
