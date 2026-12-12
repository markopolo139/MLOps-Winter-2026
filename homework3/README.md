# MLOps Homework 3: Cloud Deployment on Google Cloud (VM & Serverless)

This directory implements **both Part A (Virtual Machine)** and **Part B (Serverless)** from [`HOMEWORK3.md`](HOMEWORK3.md) on **Google Cloud Platform (GCP)** using the trained CIFAR-100 ResNet model from Homework 1 & 2, exported to **ONNX** (`9.52 MB`) and served via **ONNX Runtime + FastAPI** within the **GCP Always Free Tier**.

---

## Acceptance Criteria Checklist

| Part | Requirement | Implementation & Live Verification | Status |
|---|---|---|---|
| **Part A (VM)** | Dockerfile, serving code & client in repo | [`part_a_vm/app.py`](part_a_vm/app.py), [`part_a_vm/Dockerfile`](part_a_vm/Dockerfile), [`part_a_vm/deploy_vm.sh`](part_a_vm/deploy_vm.sh), [`client.py`](client.py) | **PASS** |
| **Part A (VM)** | Live request from local machine to remote VM | Verified `http://104.154.176.40:8000/predict` → `[69] rocket (99.00%)` (`6.09–6.45 ms` server inference) | **PASS** |
| **Part A (VM)** | SSH into VM & show `docker logs` | Verified via `gcloud compute ssh cifar100-vm` → `docker logs cifar100-server` showing live `[PART_A_VM]` requests | **PASS** |
| **Part B (Serverless)** | Handler (model loaded outside handler), Dockerfile & client in repo | [`part_b_serverless/handler.py`](part_b_serverless/handler.py), [`part_b_serverless/Dockerfile`](part_b_serverless/Dockerfile), [`part_b_serverless/deploy_cloud_run.sh`](part_b_serverless/deploy_cloud_run.sh) | **PASS** |
| **Part B (Serverless)** | Live request to serverless HTTPS endpoint | Verified `https://cifar100-serverless-pboudvejza-uc.a.run.app/predict` → `[69] rocket (99.00%)` | **PASS** |
| **Part B (Serverless)** | Cloud Logging entries for live requests | Verified structured JSON logs (`event=predict`, `request_id=8dd30936`, `395f434e`) via `gcloud logging read` | **PASS** |

---

## 1. ONNX Model Export (`export_onnx.py`)

To fit comfortably inside an Always Free **`e2-micro`** (`1 GB RAM`) and achieve sub-second cold starts on **Cloud Run** (and keep both container images well under Artifact Registry's `500 MB` Always Free quota), the trained `CIFAR100ResNet` weights from [`../homework2/models/cifar100_resnet_state.pt`](../homework2/models/cifar100_resnet_state.pt) were exported to a single self-contained ONNX file:

- **Artifact**: [`model/cifar100_resnet.onnx`](model/cifar100_resnet.onnx) (`9.524 MB`, opset `17`, dynamic `batch_size` axis) + [`model/model_metadata.json`](model/model_metadata.json)
- **PyTorch vs. ONNX Runtime max abs diff**: `3.81e-06` across batch sizes `1`, `4`, and `16`
- **Local CPU ONNX Runtime latency**: `2.328 ms` per sample
- **Sample test payload**: Test image `#13` (`[69] rocket`, `99.00%` confidence) saved as [`sample_image.png`](sample_image.png) and [`sample_request.json`](sample_request.json)

```bash
python export_onnx.py
```

---

## 2. GCP Always Free Tier Architecture (`mlops-hw4`)

- **Region / Zone**: `us-central1` / `us-central1-a` (Always Free Tier eligible)
- **Part A (GCE VM)**: `cifar100-vm` — `e2-micro`, `30 GB pd-standard`, Container-Optimized OS (`cos-stable`), firewall rule `allow-cifar100-vm-8000` (`tcp:8000` restricted to client IP by default, or `0.0.0.0/0` with `--public`)
- **Part B (Cloud Run)**: `cifar100-serverless` — `512Mi` RAM, `1` vCPU, `min-instances=0` (scales to zero when idle), `max-instances=2`, `timeout=60s`, `--allow-unauthenticated`
- **Artifact Registry (`mlops-hw3`)**: Total size for **both** images (`cifar100-vm` + `cifar100-serverless`) = **`209.383 MB`** (under the `500 MB` Always Free limit)

*(Implementation note: On Container-Optimized OS, `/root` is read-only, so [`part_a_vm/deploy_vm.sh`](part_a_vm/deploy_vm.sh) configures `HOME=/tmp` and `DOCKER_CONFIG=/tmp/.docker` before running `docker-credential-gcr`.)*

---

## 3. Verified Live Outputs

### Part A — Google Compute Engine (`http://104.154.176.40:8000`)

Client calls from laptop:
```bash
python client.py --url http://104.154.176.40:8000 --payload sample_request.json
python client.py --url http://104.154.176.40:8000 --image sample_image.png
```

```text
Target URL          : http://104.154.176.40:8000
Deployment          : part_a_gce_vm (health=ok, 374.5 ms)
Input               : tensor payload (sample_request.json)
Request ID          : 92a56514
Server Inference    : 6.454 ms
Client Round-Trip   : 436.95 ms
Top-1 Prediction    : [69] rocket (99.00%)

Top-5 Predictions:
  1. [69] rocket               :  99.00%
  2. [76] skyscraper           :   0.31%
  3. [56] palm_tree            :   0.26%
  4. [40] lamp                 :   0.18%
  5. [23] cloud                :   0.06%
```

```text
Target URL          : http://104.154.176.40:8000
Deployment          : part_a_gce_vm (health=ok, 649.2 ms)
Input               : image_base64 (sample_image.png)
Request ID          : 234a2179
Server Inference    : 6.093 ms
Client Round-Trip   : 202.78 ms
Top-1 Prediction    : [69] rocket (99.00%)
```

Container logs observed over SSH (`gcloud compute ssh cifar100-vm --zone=us-central1-a --command="docker logs --tail 25 cifar100-server"`):
```text
2026-12-12 20:43:38,663 [INFO] Loaded ONNX model cifar100_resnet.onnx (9.52 MB) in 66.83 ms
INFO:     188.47.116.60:25109 - "GET /health HTTP/1.1" 200 OK
2026-12-12 20:44:05,440 [INFO] [PART_A_VM] req=92a56514 client=188.47.116.60 batch=1 inference_ms=6.454 top1=rocket (99.00%)
INFO:     188.47.116.60:25109 - "POST /predict HTTP/1.1" 200 OK
INFO:     188.47.116.60:25110 - "GET /health HTTP/1.1" 200 OK
2026-12-12 20:44:06,385 [INFO] [PART_A_VM] req=234a2179 client=188.47.116.60 batch=1 inference_ms=6.093 top1=rocket (99.00%)
INFO:     188.47.116.60:25110 - "POST /predict HTTP/1.1" 200 OK
```

### Part B — Google Cloud Run (`https://cifar100-serverless-pboudvejza-uc.a.run.app`)

Cold-start and warm-start client calls from laptop:
```bash
python client.py --url https://cifar100-serverless-pboudvejza-uc.a.run.app --payload sample_request.json
python client.py --url https://cifar100-serverless-pboudvejza-uc.a.run.app --image sample_image.png
```

```text
# Request 1 (Cold Start)
Target URL          : https://cifar100-serverless-pboudvejza-uc.a.run.app
Deployment          : part_b_cloud_run (health=ok, 528.4 ms)
Input               : tensor payload (sample_request.json)
Request ID          : 8dd30936
Cold Start          : True (model_load_ms=230.639 ms)
Server Inference    : 10.271 ms
Client Round-Trip   : 403.42 ms
Top-1 Prediction    : [69] rocket (99.00%)

# Request 2 (Warm Instance)
Target URL          : https://cifar100-serverless-pboudvejza-uc.a.run.app
Deployment          : part_b_cloud_run (health=ok, 270.6 ms)
Input               : image_base64 (sample_image.png)
Request ID          : 395f434e
Cold Start          : False (model_load_ms=0.0 ms)
Server Inference    : 4.061 ms
Client Round-Trip   : 308.02 ms
Top-1 Prediction    : [69] rocket (99.00%)
```

Structured Cloud Logging entries (`gcloud logging read 'resource.type="cloud_run_revision" AND resource.labels.service_name="cifar100-serverless"' --limit=15 --format="table(timestamp,severity,jsonPayload.event,jsonPayload.request_id,jsonPayload.message)"`):
```text
TIMESTAMP                    SEVERITY  EVENT    REQUEST_ID  MESSAGE
2026-12-12T20:36:56.246770Z  INFO      predict  395f434e    Predicted rocket (99.00%) in 4.06 ms (cold_start=False)
2026-12-12T20:36:55.589014Z  INFO      predict  8dd30936    Predicted rocket (99.00%) in 10.27 ms (cold_start=True)
```

---

## 4. Live Class Demo Guide

1. **If demonstrating from classroom Wi-Fi** (your public IP changed), update the VM firewall rule (or open temporarily with `--public`):
   ```bash
   MY_IP=$(curl -s https://checkip.amazonaws.com)
   gcloud compute firewall-rules update allow-cifar100-vm-8000 --source-ranges="${MY_IP}/32" --project=mlops-hw4
   ```
2. **Part A Demo (2 terminals)**:
   - Terminal 1 (SSH logs): `gcloud compute ssh cifar100-vm --zone=us-central1-a --project=mlops-hw4 --command="docker logs -f cifar100-server"`
   - Terminal 2 (client): `python client.py --url http://$(gcloud compute instances describe cifar100-vm --zone=us-central1-a --project=mlops-hw4 --format='value(networkInterfaces[0].accessConfigs[0].natIP)'):8000 --image sample_image.png`
3. **Part B Demo**:
   - Send request: `python client.py --url https://cifar100-serverless-pboudvejza-uc.a.run.app --image sample_image.png`
   - Show logs: `gcloud logging read 'resource.type="cloud_run_revision" AND resource.labels.service_name="cifar100-serverless"' --project=mlops-hw4 --limit=15 --format="table(timestamp,severity,jsonPayload.event,jsonPayload.request_id,jsonPayload.message)"`

---

## 5. Cost Protection & Full Cleanup (Teardown)

> **Important:** A GCP Billing Budget (e.g., 10 PLN) sends email alerts — it does **not** automatically stop resources. Stopping the VM between demos and deleting all resources afterward guarantees `$0` ongoing charges.

### Pause the VM between now and class (keeps disk, stops VM compute)
```bash
gcloud compute instances stop cifar100-vm --zone=us-central1-a --project=mlops-hw4
# Start again right before class:
gcloud compute instances start cifar100-vm --zone=us-central1-a --project=mlops-hw4
```
*(Note: Cloud Run already scales to `0` instances when idle.)*

### Full Cleanup After Homework Grading
Run the included teardown script to delete the GCE VM, firewall rule, Cloud Run service, Artifact Registry repository, and Cloud Build staging GCS buckets:
```bash
cd /home/patryk/Desktop/masters/mlops/homework3
./teardown_gcp.sh
```
For complete peace of mind once grading is finished, you can also unlink billing or delete the `mlops-hw4` project in **Google Cloud Console → IAM & Admin → Settings → Shut down**.

---

## Repository Structure

```text
homework3/
├── HOMEWORK3.md                        # Original assignment instructions
├── README.md                           # Architecture, live verified outputs, demo & cleanup guide
├── .gitignore
├── .gcloudignore / .dockerignore
├── requirements-export.txt
├── export_onnx.py                      # Exports CIFAR100ResNet -> model/cifar100_resnet.onnx
├── client.py                           # Shared client supporting tensor JSON & base64 images
├── teardown_gcp.sh                     # Deletes VM, firewall, Cloud Run, Artifact Registry & GCS buckets
├── sample_image.png                    # CIFAR-100 test image #13 ([69] rocket)
├── sample_request.json                 # Normalized tensor payload for #13
├── model/
│   ├── cifar100_resnet.onnx            # Self-contained ONNX model (9.52 MB)
│   └── model_metadata.json
├── part_a_vm/
│   ├── app.py                          # FastAPI + ONNX Runtime service for GCE VM
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── cloudbuild.yaml
│   └── deploy_vm.sh                    # Builds image & provisions Always Free e2-micro VM
└── part_b_serverless/
    ├── handler.py                      # Cloud Run handler (loads ONNX once outside handler)
    ├── requirements.txt
    ├── Dockerfile
    ├── cloudbuild.yaml
    └── deploy_cloud_run.sh             # Builds image & deploys to Cloud Run (min-instances=0)
```
