"""
Implementations of:
  - Bare LLM (no retrieval, no tools — baseline to verify niche corpus difficulty)
  - System A: Classic Single-Shot RAG (`semantic_search` top-k -> single LLM call)
  - System B: Tool-Using ReAct Agent (loop over the same knowledge base with 4 tools)
"""

from __future__ import annotations

import json
import time
from dataclasses import asdict, dataclass, field
from typing import Any

from src.llm_client import OllamaClient
from src.store import VulkanKnowledgeBase

SYSTEM_BASE_RULES = (
    "You are a precise Vulkan API specification assistant answering questions about the "
    "Khronos Vulkan Extensions Registry. Be concise and factual. Cite exact extension names "
    "(e.g. VK_...), extension numbers, authors, struct/command/enum identifiers, and "
    "dependencies whenever present. Never invent extension names, numbers, or symbols. "
    "If the requested information is not present in the provided knowledge base, explicitly "
    "state that it is not found in the database."
)

AGENT_TOOLS: list[dict[str, Any]] = [
    {
        "type": "function",
        "function": {
            "name": "semantic_search",
            "description": (
                "Vector similarity search over Vulkan extension chunks. Best for conceptual "
                "descriptions, purpose, or behavior queries."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Natural-language search query"},
                    "k": {"type": "integer", "description": "Number of chunks to return (1-15)", "default": 5},
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "keyword_search",
            "description": (
                "Exact identifier + BM25 lexical search over Vulkan extension chunks. Best for "
                "exact extension numbers (e.g. '425'), VK_* names, Vk* struct names, or enum constants."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Exact identifier, number, or keywords"},
                    "k": {"type": "integer", "description": "Number of chunks to return (1-15)", "default": 8},
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "list_documents",
            "description": (
                "Lists and counts Vulkan extensions in the registry matching optional metadata filters "
                "(prefix, author, depends_on, promoted_to). Ideal for counting/aggregation queries "
                "or browsing extensions by vendor."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "prefix": {"type": "string", "description": "Extension name prefix, e.g. 'VK_ARM_'"},
                    "author": {"type": "string", "description": "Vendor/author code, e.g. 'ARM', 'VALVE', 'QCOM'"},
                    "depends_on": {"type": "string", "description": "Substring to match in depends field"},
                    "promoted_to": {"type": "string", "description": "Substring to match in promotedto field"},
                    "limit": {"type": "integer", "description": "Max documents to return (up to 200)", "default": 50},
                },
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_document",
            "description": (
                "Reads the complete specification & XML metadata document for a specific extension "
                "by exact doc_id (e.g. 'VK_ARM_render_pass_striped'). Essential for multi-hop follow-ups."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "doc_id": {"type": "string", "description": "Exact extension doc_id"},
                    "offset": {"type": "integer", "description": "Character offset for pagination", "default": 0},
                    "max_chars": {"type": "integer", "description": "Max characters to read", "default": 6000},
                },
                "required": ["doc_id"],
            },
        },
    },
]


@dataclass
class AgentStep:
    """Recorded trace of one model turn inside the System B agent loop."""

    step: int
    thinking: str
    assistant_content: str
    tool_calls: list[dict[str, Any]]
    tool_results: list[dict[str, Any]]
    prompt_tokens: int
    completion_tokens: int
    latency_sec: float


@dataclass
class SystemResult:
    """Unified evaluation output for Bare LLM, System A (RAG), and System B (Agent)."""

    system: str
    answer: str
    model_calls: int
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    latency_sec: float
    thinking: str = ""
    retrieved_chunks: list[dict[str, Any]] = field(default_factory=list)
    steps: list[AgentStep] = field(default_factory=list)
    hit_max_steps: bool = False

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        return data


def run_bare_llm(question: str, llm: OllamaClient) -> SystemResult:
    """Baseline check: asks the LLM directly with zero retrieval and zero tools."""
    messages = [
        {
            "role": "system",
            "content": (
                "You are a Vulkan API expert. Answer the user's question concisely and factually "
                "from your own knowledge. If you are not sure, say you do not know."
            ),
        },
        {"role": "user", "content": question},
    ]
    resp = llm.chat(messages)
    return SystemResult(
        system="bare_llm",
        answer=resp.content,
        thinking=resp.thinking,
        model_calls=1,
        prompt_tokens=resp.prompt_tokens,
        completion_tokens=resp.completion_tokens,
        total_tokens=resp.total_tokens,
        latency_sec=resp.latency_sec,
    )


def run_rag(
    question: str,
    kb: VulkanKnowledgeBase,
    llm: OllamaClient,
    top_k: int = 5,
) -> SystemResult:
    """System A: Single vector search + single LLM generation call."""
    t0 = time.perf_counter()
    chunks = kb.semantic_search(question, k=top_k)

    context_blocks = []
    for i, c in enumerate(chunks, start=1):
        context_blocks.append(
            f"--- Context Chunk {i} (doc_id={c['doc_id']}, similarity={c['score']}) ---\n{c['text']}"
        )
    context_str = "\n\n".join(context_blocks)

    messages = [
        {
            "role": "system",
            "content": (
                f"{SYSTEM_BASE_RULES}\n\n"
                "Answer ONLY using the retrieved context chunks below. If the chunks do not contain "
                "enough information to answer completely, state what is missing or say it is not in "
                "the provided context."
            ),
        },
        {
            "role": "user",
            "content": f"Retrieved Context:\n{context_str}\n\nQuestion: {question}",
        },
    ]
    resp = llm.chat(messages)
    total_latency = round(time.perf_counter() - t0, 4)

    return SystemResult(
        system="rag",
        answer=resp.content,
        thinking=resp.thinking,
        model_calls=1,
        prompt_tokens=resp.prompt_tokens,
        completion_tokens=resp.completion_tokens,
        total_tokens=resp.total_tokens,
        latency_sec=total_latency,
        retrieved_chunks=chunks,
    )


def _dispatch_tool(kb: VulkanKnowledgeBase, name: str, args: dict[str, Any]) -> Any:
    """Executes one tool call against the shared VulkanKnowledgeBase."""
    try:
        if name == "semantic_search":
            return kb.semantic_search(
                query=str(args.get("query", "")),
                k=int(args.get("k", 5)),
            )
        if name == "keyword_search":
            return kb.keyword_search(
                query=str(args.get("query", "")),
                k=int(args.get("k", 8)),
            )
        if name == "list_documents":
            return kb.list_documents(
                prefix=str(args.get("prefix", "")),
                author=str(args.get("author", "")),
                depends_on=str(args.get("depends_on", "")),
                promoted_to=str(args.get("promoted_to", "")),
                limit=int(args.get("limit", 50)),
            )
        if name == "read_document":
            return kb.read_document(
                doc_id=str(args.get("doc_id", "")),
                offset=int(args.get("offset", 0)),
                max_chars=int(args.get("max_chars", 6000)),
            )
        return {"error": f"Unknown tool: {name}"}
    except Exception as exc:
        return {"error": f"Tool '{name}' raised {type(exc).__name__}: {exc}"}


def run_agent(
    question: str,
    kb: VulkanKnowledgeBase,
    llm: OllamaClient,
    max_steps: int = 10,
) -> SystemResult:
    """System B: ReAct tool-calling loop over the shared VulkanKnowledgeBase."""
    t0 = time.perf_counter()
    agent_instructions = (
        f"{SYSTEM_BASE_RULES}\n\n"
        "You have search and browsing tools over the Vulkan Extensions Registry:\n"
        "- Use `list_documents` to filter/count/list extensions by prefix, author, dependency, or promotion.\n"
        "- Use `keyword_search` for exact extension numbers, VK_* / Vk* / vk* identifiers, or exact strings.\n"
        "- Use `semantic_search` for natural-language concept or description queries.\n"
        "- Use `read_document` to inspect the full metadata and specification of a specific extension.\n"
        "Verify multi-hop facts and exact numbers by reading the relevant documents before answering. "
        "If an extension or symbol does not exist after searching with exact keywords/listing, state "
        "explicitly that it is not in the database."
    )

    messages: list[dict[str, Any]] = [
        {"role": "system", "content": agent_instructions},
        {"role": "user", "content": question},
    ]

    steps: list[AgentStep] = []
    model_calls = 0
    prompt_tokens = 0
    completion_tokens = 0
    final_answer = ""
    hit_max_steps = False

    for step_idx in range(1, max_steps + 1):
        resp = llm.chat(messages, tools=AGENT_TOOLS)
        model_calls += 1
        prompt_tokens += resp.prompt_tokens
        completion_tokens += resp.completion_tokens

        if not resp.tool_calls:
            steps.append(
                AgentStep(
                    step=step_idx,
                    thinking=resp.thinking,
                    assistant_content=resp.content,
                    tool_calls=[],
                    tool_results=[],
                    prompt_tokens=resp.prompt_tokens,
                    completion_tokens=resp.completion_tokens,
                    latency_sec=resp.latency_sec,
                )
            )
            final_answer = resp.content
            break

        # Append assistant message preserving tool_calls for Ollama conversation state
        assistant_msg: dict[str, Any] = {
            "role": "assistant",
            "content": resp.content,
            "tool_calls": [
                {
                    "type": "function",
                    "function": {"name": tc["name"], "arguments": tc["arguments"]},
                }
                for tc in resp.tool_calls
            ],
        }
        messages.append(assistant_msg)

        tool_results: list[dict[str, Any]] = []
        for tc in resp.tool_calls:
            obs = _dispatch_tool(kb, tc["name"], tc["arguments"])
            obs_str = json.dumps(obs, ensure_ascii=False)
            if len(obs_str) > 8000:
                obs_str = obs_str[:8000] + "... [truncated]"
            tool_results.append({"tool": tc["name"], "arguments": tc["arguments"], "result": obs})
            messages.append({"role": "tool", "content": obs_str})

        steps.append(
            AgentStep(
                step=step_idx,
                thinking=resp.thinking,
                assistant_content=resp.content,
                tool_calls=resp.tool_calls,
                tool_results=tool_results,
                prompt_tokens=resp.prompt_tokens,
                completion_tokens=resp.completion_tokens,
                latency_sec=resp.latency_sec,
            )
        )
    else:
        hit_max_steps = True
        messages.append(
            {
                "role": "user",
                "content": (
                    "You have reached the tool-step limit. Provide your best final answer now "
                    "based strictly on the observations collected above."
                ),
            }
        )
        final_resp = llm.chat(messages, tools=None)
        model_calls += 1
        prompt_tokens += final_resp.prompt_tokens
        completion_tokens += final_resp.completion_tokens
        final_answer = final_resp.content
        steps.append(
            AgentStep(
                step=max_steps + 1,
                thinking=final_resp.thinking,
                assistant_content=final_resp.content,
                tool_calls=[],
                tool_results=[],
                prompt_tokens=final_resp.prompt_tokens,
                completion_tokens=final_resp.completion_tokens,
                latency_sec=final_resp.latency_sec,
            )
        )

    total_latency = round(time.perf_counter() - t0, 4)
    return SystemResult(
        system="agent",
        answer=final_answer,
        model_calls=model_calls,
        prompt_tokens=prompt_tokens,
        completion_tokens=completion_tokens,
        total_tokens=prompt_tokens + completion_tokens,
        latency_sec=total_latency,
        steps=steps,
        hit_max_steps=hit_max_steps,
    )
