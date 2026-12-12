"""
Shared HTTP client for testing Part A (GCE VM) and Part B (Cloud Run Serverless)
endpoints locally or over the internet.

Supports sending either:
  - `--payload sample_request.json` (normalized `(1, 3, 32, 32)` tensor)
  - `--image sample_image.png` (base64-encoded PNG/JPEG image)
"""

from __future__ import annotations

import argparse
import base64
import json
import time
from pathlib import Path

import httpx

HW3_DIR = Path(__file__).resolve().parent


def main() -> None:
    parser = argparse.ArgumentParser(description="Send inference request to HW3 cloud service")
    parser.add_argument("--url", type=str, required=True, help="Base URL (e.g. http://IP:8000 or https://...run.app)")
    parser.add_argument(
        "--payload",
        type=Path,
        default=HW3_DIR / "sample_request.json",
        help="Path to JSON tensor payload",
    )
    parser.add_argument(
        "--image",
        type=Path,
        default=None,
        help="Optional PNG/JPEG image file to encode as base64 instead of --payload",
    )
    parser.add_argument("--timeout", type=float, default=60.0)
    args = parser.parse_args()

    base_url = args.url.rstrip("/")

    with httpx.Client(timeout=args.timeout) as client:
        health_t0 = time.perf_counter()
        health_resp = client.get(f"{base_url}/health")
        health_ms = (time.perf_counter() - health_t0) * 1000.0
        health_resp.raise_for_status()
        health_data = health_resp.json()

        if args.image is not None:
            b64 = base64.b64encode(args.image.read_bytes()).decode("ascii")
            body = {"image_base64": b64}
            input_desc = f"image_base64 ({args.image.name})"
        else:
            body = json.loads(args.payload.read_text(encoding="utf-8"))
            input_desc = f"tensor payload ({args.payload.name})"

        pred_t0 = time.perf_counter()
        pred_resp = client.post(f"{base_url}/predict", json=body)
        rtt_ms = (time.perf_counter() - pred_t0) * 1000.0
        pred_resp.raise_for_status()
        pred_data = pred_resp.json()

    top_pred = pred_data["predictions"][0]
    print(f"Target URL          : {base_url}")
    print(f"Deployment          : {pred_data.get('deployment')} (health={health_data.get('status')}, {health_ms:.1f} ms)")
    print(f"Input               : {input_desc}")
    print(f"Request ID          : {pred_data.get('request_id')}")
    if "is_cold_start" in pred_data:
        print(
            f"Cold Start          : {pred_data['is_cold_start']} "
            f"(model_load_ms={pred_data.get('model_load_ms', 0.0)} ms)"
        )
    print(f"Server Inference    : {pred_data.get('server_inference_ms')} ms")
    print(f"Client Round-Trip   : {rtt_ms:.2f} ms")
    print(
        f"Top-1 Prediction    : [{top_pred['class_id']}] {top_pred['class_name']} "
        f"({top_pred['confidence'] * 100:.2f}%)"
    )
    print("\nTop-5 Predictions:")
    for rank, item in enumerate(top_pred["top5"], start=1):
        print(
            f"  {rank}. [{item['class_id']:2d}] {item['class_name']:20s} : "
            f"{item['probability'] * 100:6.2f}%"
        )


if __name__ == "__main__":
    main()
