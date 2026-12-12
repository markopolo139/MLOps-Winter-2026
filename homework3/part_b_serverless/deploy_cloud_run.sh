#!/usr/bin/env bash
set -euo pipefail

# Deploy Part B: CIFAR-100 ONNX FastAPI handler to Google Cloud Run (Always Free Tier).

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HW3_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"

GCLOUD_BIN="${GCLOUD_BIN:-$(command -v gcloud || echo "$HOME/google-cloud-sdk/bin/gcloud")}"
if [[ ! -x "$GCLOUD_BIN" ]]; then
  echo "Error: gcloud CLI not found. Install Google Cloud SDK or set GCLOUD_BIN." >&2
  exit 1
fi
gcloud_q() {
  "$GCLOUD_BIN" --quiet "$@"
}

PROJECT_ID="${GCP_PROJECT_ID:-$(gcloud_q config get-value project 2>/dev/null || true)}"
if [[ -z "$PROJECT_ID" || "$PROJECT_ID" == "(unset)" ]]; then
  echo "Error: GCP_PROJECT_ID is not set and gcloud default project is unset." >&2
  echo "Run: gcloud config set project YOUR_PROJECT_ID" >&2
  exit 1
fi

REGION="${GCP_REGION:-us-central1}"
REPO_NAME="${REPO_NAME:-mlops-hw3}"
SERVICE_NAME="${SERVICE_NAME:-cifar100-serverless}"
IMAGE_URI="${REGION}-docker.pkg.dev/${PROJECT_ID}/${REPO_NAME}/cifar100-serverless:latest"

echo "==> Project: $PROJECT_ID | Region: $REGION | Service: $SERVICE_NAME"
echo "==> Enabling Cloud Run, Artifact Registry, Cloud Build, and Logging APIs..."
gcloud_q services enable \
  run.googleapis.com \
  artifactregistry.googleapis.com \
  cloudbuild.googleapis.com \
  logging.googleapis.com \
  --project="$PROJECT_ID"
sleep 3

if ! gcloud_q artifacts repositories describe "$REPO_NAME" \
  --location="$REGION" --project="$PROJECT_ID" >/dev/null 2>&1; then
  echo "==> Creating Artifact Registry repository '$REPO_NAME' in $REGION..."
  gcloud_q artifacts repositories create "$REPO_NAME" \
    --repository-format=docker \
    --location="$REGION" \
    --description="MLOps HW3 container images" \
    --project="$PROJECT_ID"
fi

echo "==> Building and pushing $IMAGE_URI via Cloud Build..."
(
  cd "$HW3_DIR"
  gcloud_q builds submit \
    --config=part_b_serverless/cloudbuild.yaml \
    --substitutions="_IMAGE_URI=${IMAGE_URI}" \
    --project="$PROJECT_ID" \
    .
)

echo "==> Deploying '$SERVICE_NAME' to Cloud Run (min-instances=0, max-instances=2, 512Mi)..."
gcloud_q run deploy "$SERVICE_NAME" \
  --image="$IMAGE_URI" \
  --region="$REGION" \
  --platform=managed \
  --memory=512Mi \
  --cpu=1 \
  --min-instances=0 \
  --max-instances=2 \
  --timeout=60 \
  --allow-unauthenticated \
  --project="$PROJECT_ID"

SERVICE_URL="$(gcloud_q run services describe "$SERVICE_NAME" --region="$REGION" --project="$PROJECT_ID" --format='value(status.url)')"

echo ""
echo "================================================================="
echo "Part B (Google Cloud Run) Deployed!"
echo "Service URL  : $SERVICE_URL"
echo "Health URL   : ${SERVICE_URL}/health"
echo "Predict URL  : ${SERVICE_URL}/predict"
echo "Test Client  : python client.py --url ${SERVICE_URL}"
echo "Cloud Logs   : gcloud run services logs read ${SERVICE_NAME} --region=${REGION} --limit=20"
echo "================================================================="
