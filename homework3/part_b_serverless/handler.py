"""
Part B: Serverless HTTP inference handler for Google Cloud Run.

Critically, the ONNX Runtime session and metadata are loaded ONCE at module
import time outside the request handler (`MODEL_SESSION`, `MODEL_METADATA`)
so warm invocations reuse the initialized model without reloading weights.
Structured JSON logs are emitted to stdout for Google Cloud Logging.
"""

from __future__ import annotations

import base64
import io
import json
import os
import sys
import time
import uuid
from pathlib import Path
from typing import Any, Optional

import numpy as np
import onnxruntime as ort
from fastapi import FastAPI, HTTPException
from PIL import Image
from pydantic import BaseModel

HANDLER_DIR = Path(__file__).resolve().parent
MODEL_DIR = HANDLER_DIR / "model" if (HANDLER_DIR / "model").exists() else HANDLER_DIR.parent / "model"
ONNX_PATH = MODEL_DIR / "cifar100_resnet.onnx"
META_PATH = MODEL_DIR / "model_metadata.json"


def _log_structured(payload: dict[str, Any]) -> None:
    """Writes single-line JSON structured logs parsed natively by Google Cloud Logging."""
    sys.stdout.write(json.dumps(payload, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def _load_model_once() -> tuple[ort.InferenceSession, dict[str, Any], float]:
    """Loads ONNX model outside the request handler (once per container cold start)."""
    t0 = time.perf_counter()
    metadata = json.loads(META_PATH.read_text(encoding="utf-8"))

    sess_opts = ort.SessionOptions()
    sess_opts.intra_op_num_threads = int(os.getenv("ORT_THREADS", "1"))
    sess_opts.inter_op_num_threads = 1
    session = ort.InferenceSession(
        str(ONNX_PATH),
        sess_options=sess_opts,
        providers=["CPUExecutionProvider"],
    )
    session.run(["logits"], {"images": np.zeros((1, 3, 32, 32), dtype=np.float32)})
    load_ms = round((time.perf_counter() - t0) * 1000.0, 3)

    _log_structured(
        {
            "severity": "INFO",
            "message": f"Container cold-start loaded {ONNX_PATH.name} in {load_ms:.2f} ms",
            "deployment": "part_b_cloud_run",
            "event": "model_init",
            "model_load_ms": load_ms,
            "onnx_size_mb": round(ONNX_PATH.stat().st_size / (1024 * 1024), 3),
        }
    )
    return session, metadata, load_ms


# Loaded once outside the request handler (per container instance)
MODEL_SESSION, MODEL_METADATA, MODEL_LOAD_MS = _load_model_once()
_INVOCATION_COUNT = 0

app = FastAPI(
    title="CIFAR-100 ResNet Serverless Handler (Part B: Google Cloud Run)",
    version="1.0.0",
)


class PredictRequest(BaseModel):
    images: Optional[list[Any]] = None
    image_base64: Optional[str] = None


def _preprocess_input(req: PredictRequest) -> np.ndarray:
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
        mean = np.asarray(MODEL_METADATA["normalization"]["mean"], dtype=np.float32).reshape(1, 3, 1, 1)
        std = np.asarray(MODEL_METADATA["normalization"]["std"], dtype=np.float32).reshape(1, 3, 1, 1)
        return np.ascontiguousarray((arr_chw - mean) / std)

    raise HTTPException(status_code=400, detail="Provide either `images` tensor or `image_base64`.")


@app.get("/health")
def health() -> dict[str, Any]:
    return {
        "status": "ok",
        "deployment": "part_b_cloud_run",
        "model": MODEL_METADATA["architecture"],
        "num_classes": MODEL_METADATA["num_classes"],
        "model_load_ms": MODEL_LOAD_MS,
        "invocations": _INVOCATION_COUNT,
    }


@app.post("/predict")
def predict(payload: PredictRequest) -> dict[str, Any]:
    global _INVOCATION_COUNT
    _INVOCATION_COUNT += 1
    is_cold_start = _INVOCATION_COUNT == 1

    batch = _preprocess_input(payload)
    req_id = uuid.uuid4().hex[:8]
    class_names: list[str] = MODEL_METADATA["class_names"]

    t0 = time.perf_counter()
    logits = MODEL_SESSION.run(["logits"], {"images": batch})[0]
    inference_ms = round((time.perf_counter() - t0) * 1000.0, 3)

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

    top1 = predictions[0]
    _log_structured(
        {
            "severity": "INFO",
            "message": (
                f"Predicted {top1['class_name']} ({top1['confidence'] * 100:.2f}%) "
                f"in {inference_ms:.2f} ms (cold_start={is_cold_start})"
            ),
            "deployment": "part_b_cloud_run",
            "event": "predict",
            "request_id": req_id,
            "invocation_number": _INVOCATION_COUNT,
            "is_cold_start": is_cold_start,
            "model_load_ms": MODEL_LOAD_MS if is_cold_start else 0.0,
            "batch_size": int(batch.shape[0]),
            "inference_ms": inference_ms,
            "predicted_class": top1["class_name"],
            "confidence": top1["confidence"],
        }
    )

    return {
        "deployment": "part_b_cloud_run",
        "request_id": req_id,
        "is_cold_start": is_cold_start,
        "model_load_ms": MODEL_LOAD_MS if is_cold_start else 0.0,
        "batch_size": int(batch.shape[0]),
        "server_inference_ms": inference_ms,
        "predictions": predictions,
    }
