#!/usr/bin/env bash
set -euo pipefail

# Deploy Part A: CIFAR-100 ONNX FastAPI service on an Always Free GCP e2-micro VM.
# Usage:
#   ./part_a_vm/deploy_vm.sh            # Restricts port 8000 to your current public IP
#   ./part_a_vm/deploy_vm.sh --public   # Opens port 8000 to 0.0.0.0/0 (for classroom demo)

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
ZONE="${GCP_ZONE:-us-central1-a}"
REPO_NAME="${REPO_NAME:-mlops-hw3}"
VM_NAME="${VM_NAME:-cifar100-vm}"
FIREWALL_RULE="${FIREWALL_RULE:-allow-cifar100-vm-8000}"
CONTAINER_NAME="cifar100-server"
IMAGE_URI="${REGION}-docker.pkg.dev/${PROJECT_ID}/${REPO_NAME}/cifar100-vm:latest"

SOURCE_RANGE=""
if [[ "${1:-}" == "--public" ]]; then
  SOURCE_RANGE="0.0.0.0/0"
else
  MY_IP="$(curl -s --max-time 5 https://checkip.amazonaws.com || true)"
  if [[ -n "$MY_IP" ]]; then
    SOURCE_RANGE="${MY_IP}/32"
  else
    SOURCE_RANGE="0.0.0.0/0"
  fi
fi

echo "==> Project: $PROJECT_ID | Region: $REGION | Zone: $ZONE"
echo "==> Enabling Compute, Artifact Registry, and Cloud Build APIs..."
gcloud_q services enable \
  compute.googleapis.com \
  artifactregistry.googleapis.com \
  cloudbuild.googleapis.com \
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
    --config=part_a_vm/cloudbuild.yaml \
    --substitutions="_IMAGE_URI=${IMAGE_URI}" \
    --project="$PROJECT_ID" \
    .
)

if gcloud_q compute firewall-rules describe "$FIREWALL_RULE" --project="$PROJECT_ID" >/dev/null 2>&1; then
  echo "==> Updating firewall rule '$FIREWALL_RULE' source range to $SOURCE_RANGE..."
  gcloud_q compute firewall-rules update "$FIREWALL_RULE" \
    --source-ranges="$SOURCE_RANGE" \
    --project="$PROJECT_ID"
else
  echo "==> Creating firewall rule '$FIREWALL_RULE' (tcp:8000 from $SOURCE_RANGE)..."
  gcloud_q compute firewall-rules create "$FIREWALL_RULE" \
    --allow=tcp:8000 \
    --source-ranges="$SOURCE_RANGE" \
    --target-tags=cifar100-vm \
    --description="Allow HTTP inference requests to CIFAR-100 VM" \
    --project="$PROJECT_ID"
fi

STARTUP_SCRIPT=$(cat <<EOF
#!/bin/bash
set -e
export HOME=/tmp
export DOCKER_CONFIG=/tmp/.docker
mkdir -p "\$DOCKER_CONFIG"
docker-credential-gcr configure-docker --registries=${REGION}-docker.pkg.dev
docker pull ${IMAGE_URI}
docker rm -f ${CONTAINER_NAME} >/dev/null 2>&1 || true
docker run -d --restart unless-stopped --name ${CONTAINER_NAME} -p 8000:8000 ${IMAGE_URI}
EOF
)

if gcloud_q compute instances describe "$VM_NAME" --zone="$ZONE" --project="$PROJECT_ID" >/dev/null 2>&1; then
  echo "==> VM '$VM_NAME' already exists; ensuring it is running and updating container..."
  STATUS="$(gcloud_q compute instances describe "$VM_NAME" --zone="$ZONE" --project="$PROJECT_ID" --format='value(status)')"
  if [[ "$STATUS" != "RUNNING" ]]; then
    gcloud_q compute instances start "$VM_NAME" --zone="$ZONE" --project="$PROJECT_ID"
  fi
  gcloud_q compute instances add-metadata "$VM_NAME" --zone="$ZONE" --project="$PROJECT_ID" --metadata="startup-script=${STARTUP_SCRIPT}"
  gcloud_q compute ssh "$VM_NAME" --zone="$ZONE" --project="$PROJECT_ID" --command="
    export HOME=/tmp DOCKER_CONFIG=/tmp/.docker &&
    mkdir -p \"\$DOCKER_CONFIG\" &&
    docker-credential-gcr configure-docker --registries=${REGION}-docker.pkg.dev &&
    docker pull ${IMAGE_URI} &&
    (docker rm -f ${CONTAINER_NAME} >/dev/null 2>&1 || true) &&
    docker run -d --restart unless-stopped --name ${CONTAINER_NAME} -p 8000:8000 ${IMAGE_URI}
  "
else
  echo "==> Creating Always Free e2-micro VM '$VM_NAME' (Container-Optimized OS)..."
  gcloud_q compute instances create "$VM_NAME" \
    --zone="$ZONE" \
    --machine-type=e2-micro \
    --boot-disk-type=pd-standard \
    --boot-disk-size=30GB \
    --image-family=cos-stable \
    --image-project=cos-cloud \
    --tags=cifar100-vm \
    --scopes=https://www.googleapis.com/auth/cloud-platform \
    --metadata="startup-script=${STARTUP_SCRIPT}" \
    --project="$PROJECT_ID"
fi

EXTERNAL_IP="$(gcloud_q compute instances describe "$VM_NAME" --zone="$ZONE" --project="$PROJECT_ID" --format='value(networkInterfaces[0].accessConfigs[0].natIP)')"

echo "==> Waiting for http://${EXTERNAL_IP}:8000/health ..."
for _ in $(seq 1 40); do
  if curl -s --max-time 3 "http://${EXTERNAL_IP}:8000/health" >/dev/null 2>&1; then
    break
  fi
  sleep 4
done

echo ""
echo "================================================================="
echo "Part A (GCE VM) Deployed!"
echo "External IP  : $EXTERNAL_IP"
echo "Health URL   : http://${EXTERNAL_IP}:8000/health"
echo "Predict URL  : http://${EXTERNAL_IP}:8000/predict"
echo "Firewall     : $SOURCE_RANGE"
echo "Test Client  : python client.py --url http://${EXTERNAL_IP}:8000"
echo "SSH Logs     : gcloud compute ssh ${VM_NAME} --zone=${ZONE} --command='docker logs -f ${CONTAINER_NAME}'"
echo "================================================================="
