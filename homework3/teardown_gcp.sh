#!/usr/bin/env bash
set -euo pipefail

# Clean up all GCP resources created for Homework 3 to guarantee $0 ongoing costs.

GCLOUD_BIN="${GCLOUD_BIN:-$(command -v gcloud || echo "$HOME/google-cloud-sdk/bin/gcloud")}"
if [[ ! -x "$GCLOUD_BIN" ]]; then
  echo "Error: gcloud CLI not found." >&2
  exit 1
fi
gcloud_q() {
  "$GCLOUD_BIN" --quiet "$@"
}

PROJECT_ID="${GCP_PROJECT_ID:-$(gcloud_q config get-value project 2>/dev/null || true)}"
if [[ -z "$PROJECT_ID" || "$PROJECT_ID" == "(unset)" ]]; then
  echo "Error: GCP_PROJECT_ID is not set and gcloud default project is unset." >&2
  exit 1
fi

REGION="${GCP_REGION:-us-central1}"
ZONE="${GCP_ZONE:-us-central1-a}"
REPO_NAME="${REPO_NAME:-mlops-hw3}"
VM_NAME="${VM_NAME:-cifar100-vm}"
FIREWALL_RULE="${FIREWALL_RULE:-allow-cifar100-vm-8000}"
SERVICE_NAME="${SERVICE_NAME:-cifar100-serverless}"

echo "==> Tearing down Homework 3 resources in project '$PROJECT_ID'..."

if gcloud_q compute instances describe "$VM_NAME" --zone="$ZONE" --project="$PROJECT_ID" >/dev/null 2>&1; then
  echo "==> Deleting GCE VM '$VM_NAME'..."
  gcloud_q compute instances delete "$VM_NAME" --zone="$ZONE" --project="$PROJECT_ID"
fi

if gcloud_q compute firewall-rules describe "$FIREWALL_RULE" --project="$PROJECT_ID" >/dev/null 2>&1; then
  echo "==> Deleting firewall rule '$FIREWALL_RULE'..."
  gcloud_q compute firewall-rules delete "$FIREWALL_RULE" --project="$PROJECT_ID"
fi

if gcloud_q run services describe "$SERVICE_NAME" --region="$REGION" --project="$PROJECT_ID" >/dev/null 2>&1; then
  echo "==> Deleting Cloud Run service '$SERVICE_NAME'..."
  gcloud_q run services delete "$SERVICE_NAME" --region="$REGION" --project="$PROJECT_ID"
fi

if gcloud_q artifacts repositories describe "$REPO_NAME" --location="$REGION" --project="$PROJECT_ID" >/dev/null 2>&1; then
  echo "==> Deleting Artifact Registry repository '$REPO_NAME'..."
  gcloud_q artifacts repositories delete "$REPO_NAME" --location="$REGION" --project="$PROJECT_ID"
fi

for BUCKET in "gs://${PROJECT_ID}_cloudbuild" "gs://run-sources-${PROJECT_ID}-${REGION}"; do
  if gcloud_q storage ls "$BUCKET" --project="$PROJECT_ID" >/dev/null 2>&1; then
    echo "==> Deleting Cloud Build staging bucket '$BUCKET'..."
    gcloud_q storage rm -r "$BUCKET" --project="$PROJECT_ID"
  fi
done

echo ""
echo "==> Verifying remaining resources in '$PROJECT_ID'..."
echo "VMs:"
gcloud_q compute instances list --project="$PROJECT_ID"
echo "Cloud Run services:"
gcloud_q run services list --region="$REGION" --project="$PROJECT_ID"
echo "Artifact Registry repositories:"
gcloud_q artifacts repositories list --location="$REGION" --project="$PROJECT_ID"
echo "Storage buckets:"
gcloud_q storage buckets list --project="$PROJECT_ID"
echo "==> Teardown complete."
