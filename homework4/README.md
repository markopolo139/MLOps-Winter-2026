# MLOps Homework 4: Classic RAG vs. Tool-Using Search Agent (Khronos Vulkan Extensions Registry)

This directory implements **Homework 4** ([`HOMEWORK4.md`](HOMEWORK4.md)): comparing **System A (single-shot RAG)** against **System B (a ReAct search agent)**—plus a **Bare LLM** baseline—over the exact same niche knowledge source, chunk set, vector index, and LLM.

---

## Acceptance Criteria Checklist

| Criterion | Implementation & Verification | Status |
|---|---|---|
| **Both Systems + UI in Repo** | System A (`run_rag`) & System B (`run_agent`) in [`src/systems.py`](src/systems.py); side-by-side Streamlit UI in [`app.py`](app.py) | **PASS** |
| **Same Database & Same LLM** | Both use the exact same `495` docs, `3,337` chunks ([`data/chunks.jsonl`](data/chunks.jsonl)), `BAAI/bge-small-en-v1.5` ChromaDB index, and `qwen3:latest` (`8.2B Q4_K_M`) via Ollama | **PASS** |
| **Niche Source Check (Bare LLM)** | Bare LLM scored **8.3%** (`0/12` strictly correct, `2/12` partial, `10/12` wrong) without retrieval | **PASS** |
| **10+ Mixed Questions w/ Refs** | `12` verified questions written before running systems in [`questions.json`](questions.json) across all 5 types | **PASS** |
| **Results Table Filled In** | Complete graded comparison table + summary row below and in [`results/graded_results.json`](results/graded_results.json) | **PASS** |
| **UI & Screenshots** | Side-by-side answers, RAG chunks, and Agent tool traces rendered in [`app.py`](app.py) and captured in `plots/` | **PASS** |

---

## 1. Niche Knowledge Source

- **Source**: Official **Khronos Vulkan Extensions Registry** ([`KhronosGroup/Vulkan-Docs`](https://github.com/KhronosGroup/Vulkan-Docs): `appendices/VK_*.adoc` enriched with structured `<extensions>` metadata parsed from `xml/vk.xml`), Apache-2.0 license.
- **Size**: **495** extension specification Markdown documents (`186,095` words, `1,683,337` characters, avg `375.9` words/doc), split into **3,337** overlapping chunks (`avg 94.0 words/chunk`, max `200` words / `1,400` chars, `40`-word overlap). Far too large to fit into a single prompt.
- **Why it is niche**: Vendor-specific and recent 2024–2026 extensions (e.g., `VK_ARM_shader_instrumentation`, `VK_QCOM_tile_memory_heap`, `VK_VALVE_shader_mixed_float_dot_product`, `VK_HUAWEI_hdr_vivid`) have exact extension numbers, contact handles, deprecation chains, and C struct/command names that an 8B model cannot recall reliably from pretraining weights (`0/12` strict accuracy for Bare LLM).

---

## 2. Architecture & Parity Design

- **LLM Backend**: Remote LAN Ollama server (`http://192.168.1.3:11434`, RTX 2070 Super) running **`qwen3:latest`** (`8.2B`, `Q4_K_M`, `temperature=0.0`, `num_ctx=16384`, `think=False`) via [`src/llm_client.py`](src/llm_client.py).
- **Embedder & Vector Store**: [`BAAI/bge-small-en-v1.5`](https://huggingface.co/BAAI/bge-small-en-v1.5) (384-dim cosine similarity via `fastembed` ONNX CPU, using the official BGE query prefix `"Represent this sentence for searching relevant passages: "`) stored locally in persistent ChromaDB (`chroma_db/`).
- **System A — Classic RAG (`run_rag`)**:
  - Embeds the question once, runs **1** `semantic_search(query, k=5)` query on ChromaDB, places the top-5 chunks into the prompt, and makes **1** LLM call.
- **System B — Search Agent (`run_agent`)**:
  - Runs the same LLM in a tool-calling loop (`max_steps=10`) with 4 tools over [`VulkanKnowledgeBase`](src/store.py):
    1. `semantic_search(query, k)` — identical ChromaDB vector search over the same chunks.
    2. `keyword_search(query, k)` — exact identifier/number/substring boost + BM25 lexical search (`rank_bm25`) over the exact same `chunks.jsonl`.
    3. `list_documents(prefix, author, depends_on, promoted_to, limit)` — metadata filtering & counting over `data/documents_index.json`.
    4. `read_document(doc_id, offset, max_chars)` — full document reader over `data/documents/<doc_id>.md`.

---

## 3. Setup & How to Run

```bash
cd /home/patryk/Desktop/masters/mlops/homework4
uv venv --python 3.10 .venv
source .venv/bin/activate
uv pip install -r requirements.txt

# 1. Download Khronos Vulkan-Docs and build the 495-document corpus
python download_data.py

# 2. Chunk documents, embed with BAAI/bge-small-en-v1.5, and build ChromaDB index
python build_index.py

# 3. Run the 12-question evaluation (Bare LLM, RAG, and Agent)
OLLAMA_BASE_URL=http://192.168.1.3:11434 OLLAMA_MODEL=qwen3:latest python evaluate.py

# 4. Generate evaluation comparison plots
python plot_results.py

# 5. Launch the side-by-side Streamlit UI
OLLAMA_BASE_URL=http://192.168.1.3:11434 OLLAMA_MODEL=qwen3:latest streamlit run app.py
```

---

## 4. Benchmark Results (`qwen3:latest`, 12 Questions)

Scoring rubric: `✅` = `1.0` (fully correct), `⚠️` = `0.5` (partially correct), `❌` = `0.0` (incorrect or hallucinated).

| # | Question type | Bare LLM correct? | RAG answer correct? | Agent answer correct? | Agent: number of model calls | Tokens: RAG / Agent | Latency [s]: RAG / Agent |
|---|---|---|---|---|---:|---|---|
| q01 | simple_lookup | ⚠️ | ✅ | ✅ | 2 | 1,803 / 3,922 | 3.79 / 24.06 |
| q02 | simple_lookup | ❌ | ✅ | ✅ | 2 | 1,851 / 3,896 | 3.99 / 5.73 |
| q03 | multi_hop | ❌ | ⚠️ | ⚠️ | 2 | 1,954 / 3,825 | 3.89 / 5.43 |
| q04 | multi_hop | ⚠️ | ✅ | ✅ | 2 | 2,068 / 3,854 | 3.58 / 5.84 |
| q05 | multi_hop | ❌ | ⚠️ | ⚠️ | 2 | 1,898 / 3,901 | 4.10 / 5.73 |
| q06 | exact_match | ❌ | ✅ | ✅ | 2 | 1,683 / 2,784 | 3.18 / 4.09 |
| q07 | exact_match | ❌ | ❌ | ✅ | 2 | 1,864 / 2,210 | 1.94 / 4.30 |
| q08 | exact_match | ❌ | ❌ | ✅ | 2 | 1,934 / 3,145 | 2.96 / 4.10 |
| q09 | aggregation | ❌ | ❌ | ✅ | 2 | 2,106 / 2,243 | 2.66 / 5.43 |
| q10 | aggregation | ❌ | ❌ | ✅ | 2 | 1,961 / 2,917 | 2.87 / 10.65 |
| q11 | not_in_source | ❌ | ✅ | ✅ | 2 | 1,973 / 3,724 | 2.35 / 4.51 |
| q12 | not_in_source | ❌ | ✅ | ✅ | 2 | 1,783 / 1,745 | 2.56 / 3.88 |
| **Summary** | **12 questions** | **8.3%** (`0✅ 2⚠️ 10❌`) | **58.3%** (`6✅ 2⚠️ 4❌`) | **91.7%** (`10✅ 2⚠️ 0❌`) | **24 total** (avg 2.0) | **22,878 / 38,166** (Bare: 2,054) | **37.89s / 83.76s** (Bare: 40.47s) |

*(Full raw outputs, retrieved chunks, and step-by-step agent tool traces are saved in [`results/eval_results.json`](results/eval_results.json) and [`results/graded_results.json`](results/graded_results.json).)*

---

## 5. Evaluation Plots & UI Screenshots

| Accuracy by Question Type | Tokens & Latency per Question |
|---|---|
| ![Accuracy Comparison](plots/accuracy_comparison.png) | ![Tokens and Latency](plots/tokens_and_latency.png) |

### Streamlit Side-by-Side UI (Question `q07` — Exact Match where Agent beats RAG)
![Side-by-Side UI](plots/ui_side_by_side.png)

### Streamlit Benchmark Results & Analysis View
![Benchmark Tab UI](plots/ui_benchmark_tab.png)

---

## 6. Qualitative Analysis: Where Each Approach Wins and Fails

1. **Exact Match (`q07`, `q08`) — Agent wins decisively (`100%` vs `33.3%`)**:
   - Dense embedding search (`BAAI/bge-small-en-v1.5`) failed to surface `VK_VALVE_shader_mixed_float_dot_product` for the exact struct `VkPhysicalDeviceShaderMixedFloatDotProductFeaturesVALVE` (`q07`) or `VK_QCOM_tile_memory_heap` for the exact command `vkCmdBindTileMemoryQCOM` (`q08`), so RAG honestly answered `"not found"`.
   - The Agent invoked `keyword_search` with the exact identifier, retrieved the matching extension chunk in 1 tool call, and answered both completely. (On `q06`, `"608"` happened to rank in RAG's top-5, so both succeeded.)

2. **Aggregation (`q09`, `q10`) — Agent wins decisively (`100%` vs `0%`)**:
   - Top-`k=5` RAG is structurally incapable of listing all `6` `VK_VALVE_*` or `16` `VK_ARM_*` extensions: on `q09` semantic search missed all `VK_VALVE_*` documents (claiming `0`), and on `q10` it retrieved only `2` `VK_ARM_*` chunks (claiming `"two extensions"`).
   - The Agent called `list_documents(prefix="VK_VALVE_")` and `list_documents(prefix="VK_ARM_")`, returning the exact counts and complete lists.

3. **Simple Lookup (`q01`, `q02`) & Not-in-Source (`q11`, `q12`) — Tie on quality, RAG wins on cost/latency**:
   - Both RAG and the Agent achieved `100%` on simple lookups and correctly abstained on both non-existent extensions (`VK_KHR_neural_radiance_cache` and `VkPhysicalDeviceHolographicDisplayFeaturesEXT`), whereas the Bare LLM hallucinated plausible-sounding fake details (`"David H. Eberly"`, `"VK_EXT_holographic_display"`).
   - For simple lookups, RAG used **~50% fewer tokens** (`1,803` vs `3,922` on `q01`) and lower latency (`3.79s` vs `24.06s` on `q01`, `3.99s` vs `5.73s` on `q02`).

4. **Multi-Hop (`q03`, `q04`, `q05`) — Honest failure case for the 8.2B Agent (`66.7%` both)**:
   - On `q04`, both documents (`VK_VALVE_fragment_density_map_layered` and `VK_EXT_fragment_density_map`) appeared in RAG's top-5 and in the Agent's `k=15` keyword search, so both succeeded.
   - However, on `q03` (`VK_NV_displacement_micromap` → `VK_NV_cluster_acceleration_structure`) and `q05` (`VK_QCOM_data_graph_model` → `VK_ARM_data_graph`), `qwen3:latest` (`8.2B Q4_K_M`, `think=False`) **stopped after a single tool call (`model_calls=2`)** instead of issuing a second `read_document` call for the dependency/replacement extension:
     - On `q03`, after finding `Deprecated By: VK_NV_cluster_acceleration_structure`, the Agent failed to look up `VK_NV_cluster_acceleration_structure` and hallucinated extension number `425` and contact `NVIDIA` (actual: `570`, `Vikram Kushwaha @vkushwaha`).
     - On `q05`, after finding `Depends On: VK_ARM_data_graph`, the Agent misread `VK_QCOM_data_graph_model`'s own `"Introduced Commands (0): None"` line as belonging to `VK_ARM_data_graph` (actual: `11` commands), whereas RAG at least admitted the count was missing from context.
   - **Takeaway**: Giving a small (8B) model search tools fixes lexical/aggregation blind spots immediately (`58.3% -> 91.7%`), at ~`1.67×` tokens and ~`2.2×` latency, but reliable multi-hop chaining still requires either explicit reasoning (`think=True`) or a stronger model that does not prematurely stop after the first tool call.

---

## Repository Structure

```text
homework4/
├── HOMEWORK4.md               # Original homework specification
├── README.md                  # Solution summary, results table, and analysis
├── requirements.txt
├── .gitignore
├── download_data.py           # Downloads Vulkan-Docs and generates data/documents/*.md
├── build_index.py             # Chunks docs and builds ChromaDB index (BAAI/bge-small-en-v1.5)
├── evaluate.py                # Runs Bare LLM, RAG, and Agent on questions.json
├── plot_results.py            # Generates accuracy and cost/latency comparison plots
├── app.py                     # Side-by-side Streamlit UI
├── questions.json             # 12 ground-truth benchmark questions across 5 categories
├── src/
│   ├── __init__.py
│   ├── store.py               # Shared VulkanKnowledgeBase (semantic, keyword/BM25, list, read)
│   ├── llm_client.py          # Ollama /api/chat client
│   └── systems.py             # run_bare_llm, run_rag, run_agent
├── data/
│   ├── corpus_meta.json
│   ├── documents_index.json
│   ├── chunks.jsonl           # 3,337 canonical chunks shared by RAG and Agent
│   └── documents/             # 495 cleaned Markdown extension specs
├── results/
│   ├── eval_results.json      # Raw model outputs, RAG chunks, and full agent traces
│   └── graded_results.json    # Graded summary table data
└── plots/
    ├── accuracy_comparison.png
    ├── tokens_and_latency.png
    ├── ui_side_by_side.png
    └── ui_benchmark_tab.png
```
