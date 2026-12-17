#!/usr/bin/env bash
# Run ONCE on a fresh Ubuntu 24.04 EC2 instance.
set -euo pipefail
sudo apt-get update
sudo apt-get install -y ca-certificates curl
curl -fsSL https://get.docker.com | sudo sh
sudo systemctl enable --now docker
sudo usermod -aG docker "$USER"
echo "Done. Log out and SSH in again, then run: docker compose version"
