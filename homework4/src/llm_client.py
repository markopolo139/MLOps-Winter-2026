"""
Ollama `/api/chat` client shared identically across Bare LLM, System A (RAG), and System B (Agent).
"""

from __future__ import annotations

import json
import os
import re
import time
from dataclasses import dataclass, field
from typing import Any

import httpx

THINK_BLOCK_RE = re.compile(r"<think>(.*?)</think>", re.DOTALL)


def env_flag(name: str, default: bool = False) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


@dataclass
class LLMResponse:
    """Normalized response from a single Ollama `/api/chat` call."""

    content: str
    thinking: str = ""
    tool_calls: list[dict[str, Any]] = field(default_factory=list)
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0
    latency_sec: float = 0.0
    raw_message: dict[str, Any] = field(default_factory=dict)


class OllamaClient:
    """Lightweight HTTP client for Ollama's native `/api/chat` endpoint."""

    def __init__(
        self,
        base_url: str | None = None,
        model: str | None = None,
        timeout: float = 180.0,
        temperature: float = 0.0,
        num_ctx: int = 16384,
        think: bool | None = None,
    ) -> None:
        self.base_url = (base_url or os.getenv("OLLAMA_BASE_URL", "http://192.168.1.3:11434")).rstrip("/")
        self.model = model or os.getenv("OLLAMA_MODEL", "qwen3:latest")
        self.timeout = timeout
        self.temperature = temperature
        self.num_ctx = num_ctx
        self.think = env_flag("OLLAMA_THINK", False) if think is None else think
        self._supports_think_param = True

    def check_connection(self) -> dict[str, Any]:
        """Verifies server reachability and lists installed models via `/api/tags`."""
        try:
            with httpx.Client(timeout=10.0) as client:
                resp = client.get(f"{self.base_url}/api/tags")
                resp.raise_for_status()
                data = resp.json()
            models = [m.get("name", "") for m in data.get("models", [])]
            return {
                "reachable": True,
                "base_url": self.base_url,
                "configured_model": self.model,
                "model_available": self.model in models,
                "models": models,
            }
        except Exception as exc:
            return {
                "reachable": False,
                "base_url": self.base_url,
                "configured_model": self.model,
                "model_available": False,
                "models": [],
                "error": str(exc),
            }

    def chat(
        self,
        messages: list[dict[str, Any]],
        tools: list[dict[str, Any]] | None = None,
    ) -> LLMResponse:
        """Executes a synchronous chat completion call and returns normalized metrics."""
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "options": {
                "temperature": self.temperature,
                "num_ctx": self.num_ctx,
            },
        }
        if self._supports_think_param:
            payload["think"] = self.think
        if tools:
            payload["tools"] = tools

        t0 = time.perf_counter()
        with httpx.Client(timeout=self.timeout) as client:
            resp = client.post(f"{self.base_url}/api/chat", json=payload)
            if resp.status_code == 400 and "think" in resp.text and "think" in payload:
                # Fallback for older Ollama versions that do not accept `think`
                self._supports_think_param = False
                payload.pop("think", None)
                resp = client.post(f"{self.base_url}/api/chat", json=payload)
            resp.raise_for_status()
            data = resp.json()
        latency_sec = time.perf_counter() - t0

        msg = data.get("message", {}) or {}
        raw_content = str(msg.get("content") or "")
        thinking = str(msg.get("thinking") or "")

        # Extract any inline <think>...</think> blocks if emitted inside content
        inline_thinks = THINK_BLOCK_RE.findall(raw_content)
        if inline_thinks:
            extracted = "\n".join(t.strip() for t in inline_thinks if t.strip())
            thinking = f"{thinking}\n{extracted}".strip() if thinking else extracted
            raw_content = THINK_BLOCK_RE.sub("", raw_content).strip()

        raw_tool_calls = msg.get("tool_calls") or []
        normalized_calls: list[dict[str, Any]] = []
        for idx, tc in enumerate(raw_tool_calls):
            fn = tc.get("function") or {}
            args = fn.get("arguments", {})
            if isinstance(args, str):
                try:
                    args = json.loads(args)
                except json.JSONDecodeError:
                    args = {"_raw": args}
            normalized_calls.append(
                {
                    "id": tc.get("id") or f"call_{idx}",
                    "name": fn.get("name", ""),
                    "arguments": args if isinstance(args, dict) else {},
                }
            )

        prompt_tokens = int(data.get("prompt_eval_count") or 0)
        completion_tokens = int(data.get("eval_count") or 0)

        return LLMResponse(
            content=raw_content.strip(),
            thinking=thinking.strip(),
            tool_calls=normalized_calls,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=prompt_tokens + completion_tokens,
            latency_sec=round(latency_sec, 4),
            raw_message=msg,
        )
