#!/usr/bin/env bash
# Runs on the EC2 instance. Usage: deploy.sh <image-tag>
# Rolls back to the last successful tag if the new version is unhealthy.
set -euo pipefail

NEW_TAG="${1:?usage: deploy.sh <image-tag>}"
cd "$(dirname "$0")/../.."
STATE=.last_successful_tag
compose() { docker compose -f compose.yaml -f compose.prod.yaml "$@"; }

start() {
  IMAGE_TAG="$1" compose up --detach --no-build --wait --wait-timeout 300 --remove-orphans
}

healthy() {
  for port in 3001 3002 3003 3004 3005 3006 3007 3008; do
    curl -fsS --retry 10 --retry-delay 3 --retry-all-errors "http://127.0.0.1:$port/ready" >/dev/null || return 1
  done
  curl -fsS --retry 10 --retry-delay 3 --retry-all-errors http://127.0.0.1/ >/dev/null
}

IMAGE_TAG="$NEW_TAG" compose pull

if start "$NEW_TAG" && healthy; then
  echo "$NEW_TAG" > "$STATE"
  IMAGE_TAG="$NEW_TAG" compose ps
  echo "Deployment succeeded: $NEW_TAG"
  exit 0
fi

echo "Deployment of $NEW_TAG failed" >&2
IMAGE_TAG="$NEW_TAG" compose ps --all
IMAGE_TAG="$NEW_TAG" compose logs --tail=50
if [[ -f "$STATE" ]]; then
  PREVIOUS="$(cat "$STATE")"
  echo "Rolling back to $PREVIOUS" >&2
  start "$PREVIOUS"
fi
exit 1
