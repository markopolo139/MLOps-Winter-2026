"""
Part A: FastAPI + ONNX Runtime inference service for Google Compute Engine (VM).

Loads `model/cifar100_resnet.onnx` once at startup via FastAPI lifespan and logs
every inference request clearly to stdout so `docker logs -f cifar100-server`
displays live predictions and server-side timings over SSH.
"""

from __future__ import annotations

import base64
import io
import json
import logging
import os
import sys
import time
import uuid
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any, Optional

import numpy as np
import onnxruntime as ort
from fastapi import FastAPI, HTTPException, Request
from PIL import Image
from pydantic import BaseModel

APP_DIR = Path(__file__).resolve().parent
MODEL_DIR = APP_DIR / "model" if (APP_DIR / "model").exists() else APP_DIR.parent / "model"
ONNX_PATH = MODEL_DIR / "cifar100_resnet.onnx"
META_PATH = MODEL_DIR / "model_metadata.json"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    stream=sys.stdout,
)
logger = logging.getLogger("cifar100-vm")

STATE: dict[str, Any] = {
    "session": None,
    "metadata": None,
    "started_at": 0.0,
    "total_requests": 0,
}


class PredictRequest(BaseModel):
    images: Optional[list[Any]] = None
    image_base64: Optional[str] = None


def _decode_and_preprocess(req: PredictRequest, meta: dict[str, Any]) -> np.ndarray:
    if req.images is not None:
        arr = np.asarray(req.images, dtype=np.float32)
        if arr.ndim == 3:
            arr = np.expand_dims(arr, axis=0)
        if arr.ndim != 4 or arr.shape[1:] != (3, 32, 32):
            raise HTTPException(
                status_code=400,
                detail=f"Expected `images` shape (N, 3, 32, 32) or (3, 32, 32), got {list(arr.shape)}",
            )
        return np.ascontiguousarray(arr)

    if req.image_base64:
        try:
            raw_bytes = base64.b64decode(req.image_base64)
            img = Image.open(io.BytesIO(raw_bytes)).convert("RGB").resize((32, 32))
        except Exception as exc:
            raise HTTPException(status_code=400, detail=f"Invalid image_base64 payload: {exc}") from exc

        arr_hwc = np.asarray(img, dtype=np.float32) / 255.0
        arr_chw = np.transpose(arr_hwc, (2, 0, 1))[None, ...]
        mean = np.asarray(meta["normalization"]["mean"], dtype=np.float32).reshape(1, 3, 1, 1)
        std = np.asarray(meta["normalization"]["std"], dtype=np.float32).reshape(1, 3, 1, 1)
        return np.ascontiguousarray((arr_chw - mean) / std)

    raise HTTPException(status_code=400, detail="Provide either `images` tensor or `image_base64`.")


@asynccontextmanager
async def lifespan(_app: FastAPI):
    t0 = time.perf_counter()
    metadata = json.loads(META_PATH.read_text(encoding="utf-8"))

    sess_opts = ort.SessionOptions()
    sess_opts.intra_op_num_threads = int(os.getenv("ORT_THREADS", "2"))
    sess_opts.inter_op_num_threads = 1
    session = ort.InferenceSession(
        str(ONNX_PATH),
        sess_options=sess_opts,
        providers=["CPUExecutionProvider"],
    )
    # Warm up ONNX Runtime buffers once
    session.run(["logits"], {"images": np.zeros((1, 3, 32, 32), dtype=np.float32)})
    load_ms = (time.perf_counter() - t0) * 1000.0

    STATE["session"] = session
    STATE["metadata"] = metadata
    STATE["started_at"] = time.time()
    logger.info(
        "Loaded ONNX model %s (%.2f MB) in %.2f ms",
        ONNX_PATH.name,
        ONNX_PATH.stat().st_size / (1024 * 1024),
        load_ms,
    )
    yield


app = FastAPI(
    title="CIFAR-100 ResNet Inference Service (Part A: GCE VM)",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/health")
def health() -> dict[str, Any]:
    meta = STATE["metadata"]
    return {
        "status": "ok",
        "deployment": "part_a_gce_vm",
        "model": meta["architecture"] if meta else "unknown",
        "num_classes": meta["num_classes"] if meta else 100,
        "uptime_sec": round(time.time() - STATE["started_at"], 2),
        "total_requests": STATE["total_requests"],
    }


@app.post("/predict")
def predict(payload: PredictRequest, request: Request) -> dict[str, Any]:
    session: ort.InferenceSession = STATE["session"]
    meta: dict[str, Any] = STATE["metadata"]
    class_names: list[str] = meta["class_names"]

    batch = _decode_and_preprocess(payload, meta)
    req_id = uuid.uuid4().hex[:8]
    client_ip = request.client.host if request.client else "unknown"

    t0 = time.perf_counter()
    logits = session.run(["logits"], {"images": batch})[0]
    inference_ms = (time.perf_counter() - t0) * 1000.0

    logits_shifted = logits - np.max(logits, axis=1, keepdims=True)
    exp_logits = np.exp(logits_shifted)
    probs = exp_logits / np.sum(exp_logits, axis=1, keepdims=True)

    predictions = []
    for row in probs:
        top5_idx = np.argsort(row)[::-1][:5]
        top1_id = int(top5_idx[0])
        predictions.append(
            {
                "class_id": top1_id,
                "class_name": class_names[top1_id],
                "confidence": round(float(row[top1_id]), 6),
                "top5": [
                    {
                        "class_id": int(idx),
                        "class_name": class_names[int(idx)],
                        "probability": round(float(row[int(idx)]), 6),
                    }
                    for idx in top5_idx
                ],
            }
        )

    STATE["total_requests"] += 1
    logger.info(
        "[PART_A_VM] req=%s client=%s batch=%d inference_ms=%.3f top1=%s (%.2f%%)",
        req_id,
        client_ip,
        int(batch.shape[0]),
        inference_ms,
        predictions[0]["class_name"],
        predictions[0]["confidence"] * 100.0,
    )

    return {
        "deployment": "part_a_gce_vm",
        "request_id": req_id,
        "batch_size": int(batch.shape[0]),
        "server_inference_ms": round(inference_ms, 3),
        "predictions": predictions,
    }
