# AWS EC2 deployment (PM3, section 6)

## Flow
push to `main` -> build, start and smoke-test with Compose + Node tests/coverage + Java tests/SonarQube quality gate -> publish images to GHCR (tagged with the commit SHA)
-> **wait for manual approval** (`production` environment) -> deploy to EC2 over SSH -> readiness checks
-> automatic rollback to the last successful tag on failure.

The `production` environment must actually have required reviewers enabled in GitHub Settings → Environments before the final demo. A workflow YAML environment reference alone does not guarantee manual approval. Check the reviewer setting and capture the waiting-for-review screen before approving the recorded deployment.

## Infrastructure
One Ubuntu 24.04 EC2 instance running Docker Compose: a frontend (port 80), eight services (ports 3001-3008)
and eight PostgreSQL databases reachable only on the internal Docker network. An Elastic IP gives a fixed address.

| Port | Source | Purpose |
| --- | --- | --- |
| 22 | anywhere (key authentication only) | GitHub-hosted runners have changing IPs |
| 80, 3001-3008 | team IP addresses only | frontend and APIs (the demo accounts have public passwords) |

## Design to code mapping
| Element | Artifact |
| --- | --- |
| Automated deployment | `.github/workflows/containers.yml`, job `deploy` |
| Manual approval | GitHub environment `production`, required reviewers |
| Versioned images | job `publish`, tag = commit SHA |
| Production topology | `compose.yaml` + `compose.prod.yaml` |
| Health check and rollback | `scripts/deploy/deploy.sh` |
| Server provisioning | `scripts/deploy/setup-ec2.sh` |

## Limitations
- Plain HTTP, single instance, no database backups: acceptable for a course demonstration only.
- Rollback restores images, not database contents. `db/init.sql` runs only on an empty volume.
