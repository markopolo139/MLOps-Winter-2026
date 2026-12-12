"""
Exports the trained Homework 1/2 `CIFAR100ResNet` model to a single self-contained
ONNX file (`model/cifar100_resnet.onnx`) and verifies numerical equivalence against
eager PyTorch across batch sizes [1, 4, 16].
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import shutil
import sys
import time
import types
from pathlib import Path

import numpy as np
import onnx
import onnxruntime as ort
import torch

HW3_DIR = Path(__file__).resolve().parent
HW2_DIR = HW3_DIR.parent / "homework2"


def _load_hw2_resnet_class():
    """Imports `CIFAR100ResNet` from homework2/src/model.py without requiring lightning."""
    model_py = HW2_DIR / "src" / "model.py"
    if not model_py.exists():
        raise FileNotFoundError(f"Expected Homework 2 model source at {model_py}")

    for mod_name in ("lightning", "torchmetrics", "torchmetrics.classification"):
        if mod_name not in sys.modules:
            try:
                __import__(mod_name)
            except ImportError:
                stub = types.ModuleType(mod_name)
                if mod_name == "lightning":
                    stub.LightningModule = object  # type: ignore[attr-defined]
                elif mod_name == "torchmetrics.classification":
                    stub.MulticlassAccuracy = object  # type: ignore[attr-defined]
                    stub.MulticlassF1Score = object  # type: ignore[attr-defined]
                sys.modules[mod_name] = stub

    spec = importlib.util.spec_from_file_location("hw2_model", model_py)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load module spec from {model_py}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.CIFAR100ResNet


def export_and_verify(
    state_path: Path,
    metadata_src: Path,
    out_dir: Path,
    opset_version: int = 17,
    atol: float = 1e-4,
) -> dict:
    """Loads trained weights, exports ONNX, and verifies ONNX Runtime equivalence."""
    out_dir.mkdir(parents=True, exist_ok=True)
    onnx_path = out_dir / "cifar100_resnet.onnx"
    meta_dst = out_dir / "model_metadata.json"

    metadata = json.loads(metadata_src.read_text(encoding="utf-8"))
    ckpt_obj = torch.load(str(state_path), map_location="cpu", weights_only=False)
    state_dict = ckpt_obj["state_dict"] if "state_dict" in ckpt_obj else ckpt_obj

    CIFAR100ResNet = _load_hw2_resnet_class()
    dropout = float(metadata.get("hyperparameters", {}).get("dropout_rate", 0.1))
    model = CIFAR100ResNet(
        num_classes=int(metadata.get("num_classes", 100)),
        base_channels=int(metadata.get("base_channels", 64)),
        dropout_rate=dropout,
    )
    model.load_state_dict(state_dict)
    model.eval().cpu()

    dummy_input = torch.randn(1, 3, 32, 32, dtype=torch.float32)
    export_kwargs = dict(
        args=(dummy_input,),
        f=str(onnx_path),
        input_names=["images"],
        output_names=["logits"],
        dynamic_axes={
            "images": {0: "batch_size"},
            "logits": {0: "batch_size"},
        },
        opset_version=opset_version,
        do_constant_folding=True,
    )
    # Force legacy TorchScript ONNX exporter when available so weights stay embedded in one .onnx file
    try:
        torch.onnx.export(model, **export_kwargs, dynamo=False)
    except TypeError:
        torch.onnx.export(model, **export_kwargs)

    # Ensure no external .data file was emitted and validate ONNX graph
    onnx_model = onnx.load(str(onnx_path), load_external_data=True)
    onnx.checker.check_model(onnx_model)
    shutil.copy2(metadata_src, meta_dst)

    sess_opts = ort.SessionOptions()
    sess_opts.intra_op_num_threads = 2
    sess = ort.InferenceSession(str(onnx_path), sess_options=sess_opts, providers=["CPUExecutionProvider"])

    max_diffs: dict[int, float] = {}
    rng = np.random.default_rng(42)
    with torch.inference_mode():
        for b in (1, 4, 16):
            arr = rng.standard_normal((b, 3, 32, 32), dtype=np.float32)
            pt_out = model(torch.from_numpy(arr)).numpy()
            ort_out = sess.run(["logits"], {"images": arr})[0]
            diff = float(np.max(np.abs(pt_out - ort_out)))
            max_diffs[b] = diff
            if diff > atol:
                raise AssertionError(f"ONNX mismatch at batch_size={b}: max_diff={diff:.2e} > {atol}")

    # Benchmark single-sample ONNX Runtime CPU latency
    sample = rng.standard_normal((1, 3, 32, 32), dtype=np.float32)
    for _ in range(10):
        sess.run(["logits"], {"images": sample})
    t0 = time.perf_counter()
    for _ in range(100):
        sess.run(["logits"], {"images": sample})
    ort_ms = (time.perf_counter() - t0) / 100 * 1000.0

    size_mb = onnx_path.stat().st_size / (1024 * 1024)
    return {
        "onnx_path": str(onnx_path),
        "metadata_path": str(meta_dst),
        "size_mb": round(size_mb, 3),
        "opset_version": opset_version,
        "max_abs_diffs": max_diffs,
        "ort_single_sample_ms": round(ort_ms, 3),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Export CIFAR100ResNet to ONNX")
    parser.add_argument(
        "--state-path",
        type=Path,
        default=HW2_DIR / "models" / "cifar100_resnet_state.pt",
    )
    parser.add_argument(
        "--metadata",
        type=Path,
        default=HW2_DIR / "models" / "model_metadata.json",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=HW3_DIR / "model",
    )
    parser.add_argument("--opset", type=int, default=17)
    args = parser.parse_args()

    result = export_and_verify(
        state_path=args.state_path,
        metadata_src=args.metadata,
        out_dir=args.out_dir,
        opset_version=args.opset,
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
