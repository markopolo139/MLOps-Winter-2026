"""
Side-by-side Streamlit UI comparing System A (Classic RAG) and System B (Search Agent)
over the Khronos Vulkan Extensions Registry.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import streamlit as st

HW4_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(HW4_DIR))

from src.llm_client import OllamaClient
from src.store import VulkanKnowledgeBase
from src.systems import run_agent, run_bare_llm, run_rag

QUESTIONS_PATH = HW4_DIR / "questions.json"
EVAL_RESULTS_PATH = HW4_DIR / "results" / "eval_results.json"
GRADED_RESULTS_PATH = HW4_DIR / "results" / "graded_results.json"
PLOTS_DIR = HW4_DIR / "plots"

st.set_page_config(
    page_title="HW4: RAG vs. Search Agent (Vulkan Extensions)",
    layout="wide",
)


@st.cache_resource
def get_kb() -> VulkanKnowledgeBase:
    return VulkanKnowledgeBase()


@st.cache_data
def load_questions() -> list[dict[str, Any]]:
    if QUESTIONS_PATH.exists():
        return json.loads(QUESTIONS_PATH.read_text(encoding="utf-8"))
    return []


@st.cache_data
def load_saved_eval() -> dict[str, Any] | None:
    if EVAL_RESULTS_PATH.exists():
        return json.loads(EVAL_RESULTS_PATH.read_text(encoding="utf-8"))
    return None


@st.cache_data
def load_graded_results() -> dict[str, Any] | None:
    if GRADED_RESULTS_PATH.exists():
        return json.loads(GRADED_RESULTS_PATH.read_text(encoding="utf-8"))
    return None


def render_rag_column(rag: dict[str, Any]) -> None:
    st.subheader("System A: Classic RAG")
    m1, m2, m3 = st.columns(3)
    m1.metric("Model Calls", rag.get("model_calls", 1))
    m2.metric("Tokens", rag.get("total_tokens", 0))
    m3.metric("Latency", f"{rag.get('latency_sec', 0.0):.2f} s")

    st.markdown("**Answer:**")
    st.info(rag.get("answer", ""))

    chunks = rag.get("retrieved_chunks", [])
    with st.expander(f"Retrieved Chunks ({len(chunks)})", expanded=True):
        for i, c in enumerate(chunks, start=1):
            st.markdown(
                f"**Chunk {i}** — `{c['doc_id']}` (`{c['chunk_id']}`, cosine similarity: `{c['score']}`)"
            )
            st.code(c["text"], language="markdown")


def render_agent_column(agent: dict[str, Any]) -> None:
    st.subheader("System B: Search Agent")
    steps = agent.get("steps", [])
    tool_count = sum(len(s.get("tool_calls", [])) for s in steps)
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Model Calls", agent.get("model_calls", 0))
    m2.metric("Tool Calls", tool_count)
    m3.metric("Tokens", agent.get("total_tokens", 0))
    m4.metric("Latency", f"{agent.get('latency_sec', 0.0):.2f} s")

    st.markdown("**Answer:**")
    st.success(agent.get("answer", ""))
    if agent.get("hit_max_steps"):
        st.warning("Agent reached `max_steps` limit and synthesized final answer.")

    with st.expander(f"Agent Execution Trace ({len(steps)} model turns)", expanded=True):
        for s in steps:
            step_num = s.get("step", "?")
            tcalls = s.get("tool_calls", [])
            tresults = s.get("tool_results", [])
            st.markdown(
                f"**Step {step_num}** — `prompt_tokens={s.get('prompt_tokens', 0)}`, "
                f"`completion_tokens={s.get('completion_tokens', 0)}`, "
                f"`latency={s.get('latency_sec', 0.0):.2f}s`"
            )
            if s.get("thinking"):
                st.caption(f"Reasoning: {s['thinking']}")
            if tcalls:
                for tc, tr in zip(tcalls, tresults):
                    st.markdown(f"- Tool call: `{tc['name']}({json.dumps(tc['arguments'])})`")
                    obs_preview = json.dumps(tr.get("result"), indent=2, ensure_ascii=False)
                    if len(obs_preview) > 2500:
                        obs_preview = obs_preview[:2500] + "\n... [truncated for display]"
                    st.code(obs_preview, language="json")
            else:
                st.markdown("- **Final Answer Emitted** (no further tool calls)")


def main() -> None:
    st.title("HW4: Classic RAG vs. Search Agent")
    st.caption(
        "Same knowledge source (495 Khronos Vulkan extension specs) · "
        "Same embedder (BAAI/bge-small-en-v1.5) · Same LLM (Ollama)"
    )

    kb = get_kb()
    questions = load_questions()

    with st.sidebar:
        st.header("Configuration")
        base_url = st.text_input(
            "Ollama Base URL",
            value=os.getenv("OLLAMA_BASE_URL", "http://192.168.1.3:11434"),
        )
        model_name = st.text_input(
            "Ollama Model",
            value=os.getenv("OLLAMA_MODEL", "qwen3:latest"),
        )
        top_k = st.slider("RAG top_k chunks", min_value=1, max_value=15, value=5)
        max_steps = st.slider("Agent max_steps", min_value=1, max_value=15, value=10)
        run_bare = st.checkbox("Also run Bare LLM (no retrieval)", value=True)

        if st.button("Check Ollama Connection"):
            conn = OllamaClient(base_url=base_url, model=model_name).check_connection()
            if conn["reachable"] and conn["model_available"]:
                st.success(f"Connected! `{model_name}` is ready.")
            elif conn["reachable"]:
                st.warning(f"Connected, but `{model_name}` not in {conn['models']}")
            else:
                st.error(f"Unreachable: {conn.get('error')}")

        st.divider()
        st.markdown("**Shared Knowledge Base**")
        st.json(kb.stats)

    views = ["Side-by-Side Comparison", "Benchmark Results & Analysis"]
    default_view_idx = 1 if st.query_params.get("view") == "bench" else 0
    selected_view = st.radio(
        "Navigation",
        views,
        index=default_view_idx,
        horizontal=True,
        label_visibility="collapsed",
    )

    if selected_view == views[0]:
        q_options = ["(Custom Question)"] + [
            f"{q['id']} [{q['question_type']}]: {q['question']}" for q in questions
        ]
        param_qid = st.query_params.get("qid")
        default_q_idx = 0
        if param_qid:
            for idx, q in enumerate(questions, start=1):
                if q["id"] == param_qid:
                    default_q_idx = idx
                    break
        selected_label = st.selectbox(
            "Select a benchmark question or enter your own:",
            q_options,
            index=default_q_idx,
        )

        selected_q_obj = None
        if selected_label != "(Custom Question)":
            qid = selected_label.split(" ", 1)[0]
            selected_q_obj = next((q for q in questions if q["id"] == qid), None)

        default_text = selected_q_obj["question"] if selected_q_obj else ""
        question_input = st.text_area("Question:", value=default_text, height=85)

        if selected_q_obj:
            if st.checkbox("Show Ground-Truth Reference Answer", value=True):
                st.markdown(f"**Reference Answer:** {selected_q_obj['reference_answer']}")
                st.caption(f"Source docs: {selected_q_obj['source_docs']}")

        c_run, c_load = st.columns([1, 1])
        run_live_clicked = c_run.button("Run Live Comparison", type="primary", use_container_width=True)
        load_saved_clicked = c_load.button("Load Saved Benchmark Run", use_container_width=True)

        if (
            "active_result" not in st.session_state
            and param_qid
            and selected_q_obj is not None
        ):
            saved_eval = load_saved_eval()
            if saved_eval is not None:
                match = next(
                    (r for r in saved_eval["results"] if r["id"] == selected_q_obj["id"]),
                    None,
                )
                if match:
                    st.session_state["active_result"] = match

        if run_live_clicked and question_input.strip():
            llm = OllamaClient(base_url=base_url, model=model_name)
            with st.spinner(f"Running systems with `{model_name}` at `{base_url}`..."):
                bare_res = run_bare_llm(question_input, llm).to_dict() if run_bare else None
                rag_res = run_rag(question_input, kb, llm, top_k=top_k).to_dict()
                agent_res = run_agent(question_input, kb, llm, max_steps=max_steps).to_dict()
            st.session_state["active_result"] = {
                "question": question_input,
                "bare_llm": bare_res,
                "rag": rag_res,
                "agent": agent_res,
            }

        if load_saved_clicked:
            saved_eval = load_saved_eval()
            if saved_eval is None:
                st.warning("No saved `results/eval_results.json` found yet.")
            elif selected_q_obj is None:
                st.warning("Select one of the 12 benchmark questions to load its saved run.")
            else:
                match = next(
                    (r for r in saved_eval["results"] if r["id"] == selected_q_obj["id"]),
                    None,
                )
                if match:
                    st.session_state["active_result"] = match

        active = st.session_state.get("active_result")
        if active:
            if active.get("bare_llm"):
                bare = active["bare_llm"]
                with st.expander(
                    f"Bare LLM Baseline (No Retrieval) — {bare.get('latency_sec', 0.0):.2f}s, "
                    f"{bare.get('total_tokens', 0)} tokens",
                    expanded=False,
                ):
                    st.write(bare.get("answer", ""))

            col_rag, col_agent = st.columns(2)
            with col_rag:
                render_rag_column(active["rag"])
            with col_agent:
                render_agent_column(active["agent"])

    else:
        graded = load_graded_results()
        if graded is None:
            st.info("Run `evaluate.py` and grade results to populate this dashboard.")
        else:
            summary = graded["summary"]
            s1, s2, s3, s4, s5 = st.columns(5)
            s1.metric("Bare LLM Score", f"{summary['bare_accuracy_pct']:.1f}%")
            s2.metric("RAG Score", f"{summary['rag_accuracy_pct']:.1f}%")
            s3.metric("Agent Score", f"{summary['agent_accuracy_pct']:.1f}%")
            s4.metric("Total Tokens (RAG / Agent)", f"{summary['rag_total_tokens']} / {summary['agent_total_tokens']}")
            s5.metric("Total Time (RAG / Agent)", f"{summary['rag_total_latency_sec']:.1f}s / {summary['agent_total_latency_sec']:.1f}s")

            df_rows = []
            for r in graded["rows"]:
                df_rows.append(
                    {
                        "#": r["id"],
                        "Type": r["question_type"],
                        "Bare LLM": r["bare_grade"],
                        "RAG": r["rag_grade"],
                        "Agent": r["agent_grade"],
                        "Agent Calls": r["agent_model_calls"],
                        "Tokens (RAG / Agent)": f"{r['rag_tokens']} / {r['agent_tokens']}",
                        "Latency [s] (RAG / Agent)": f"{r['rag_latency_sec']:.2f} / {r['agent_latency_sec']:.2f}",
                        "Notes": r.get("notes", ""),
                    }
                )
            st.dataframe(pd.DataFrame(df_rows), use_container_width=True, hide_index=True)

            acc_plot = PLOTS_DIR / "accuracy_comparison.png"
            cost_plot = PLOTS_DIR / "tokens_and_latency.png"
            p1, p2 = st.columns(2)
            if acc_plot.exists():
                p1.image(str(acc_plot), caption="Accuracy by Question Type")
            if cost_plot.exists():
                p2.image(str(cost_plot), caption="Tokens & Latency per Question")


if __name__ == "__main__":
    main()
