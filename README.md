# Student Services Platform

A full-stack student services platform for campus life: authentication, housing, transportation, student clubs, dining, communication, library and payments. Eight independent PostgreSQL-backed microservices support the browser client.

**CSE454 — Advanced Software Engineering | Alamein International University | PM4 — Final Delivery**

Repository: <https://github.com/AdelSobhyy/student-services-platform>  
Release: [v1.0.0 release page](https://github.com/AdelSobhyy/student-services-platform/releases/tag/v1.0.0) and [tagged source ZIP](https://github.com/AdelSobhyy/student-services-platform/archive/refs/tags/v1.0.0.zip).  
Team demo video: [Watch the PM4 team demo (OneDrive)](https://aiuedueg-my.sharepoint.com/:v:/g/personal/adel_abdelhamid_2024_aiu_edu_eg/IQCkY9WW--NOS61cf5zEU3r0AVk85ig-1cLEZUbx_AAFKN4?nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJPbmVEcml2ZUZvckJ1c2luZXNzIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXciLCJyZWZlcnJhbFZpZXciOiJNeUZpbGVzTGlua0NvcHkifX0&e=14Oo0Y). See also the [recording runbook](docs/pm4-demo.md).

| Area | Technology |
| --- | --- |
| Backend | Node.js 24, Express 5, PostgreSQL 17 |
| Frontend | Dependency-free single-page app, served by Nginx |
| Containers | Docker, Docker Compose, Kubernetes (Minikube), Kustomize |
| CI / registry | GitHub Actions, Jenkins, GHCR, SonarQube |
| Deployment | AWS EC2 (Docker Compose) |
| Monitoring | Prometheus, Blackbox Exporter, Grafana |
| PM2 design model | Java 21, JUnit 5, Mockito, JaCoCo |

## Verified CI and AWS deployment

The following successful runs verify commit [`c2099a8`](https://github.com/AdelSobhyy/student-services-platform/commit/c2099a890697a06992c3f4338d0aa60b31ceb0c8):

| Workflow | Verified result | Evidence |
| --- | --- | --- |
| Service Tests and Coverage #2 | All eight service test and coverage jobs passed | [Successful run](https://github.com/AdelSobhyy/student-services-platform/actions/runs/50172066031) |
| PM2 Java quality checks #33 | Java tests, coverage checks and the SonarQube quality gate passed on rerun | [Successful run](https://github.com/AdelSobhyy/student-services-platform/actions/runs/50172065910) |
| Build test and publish containers #46 | Compose smoke tests, all nine image publications, and AWS EC2 deployment and readiness verification passed | [Successful run](https://github.com/AdelSobhyy/student-services-platform/actions/runs/50172066070) |

The verified AWS deployment targets `ssp-prod` at <http://100.57.184.227>. Web/API access is restricted to the configured team IP, and availability depends on the AWS Academy lab and EC2 instance being running. This is evidence of a successful deployment, not a continuous uptime guarantee. See the [AWS deployment guide](docs/aws-deployment.md) for the production topology and rollback behavior.

These runs verify the application deployment; the separate monitoring overlay and Kubernetes runtime require their own verification.

### Latest baseline verification

The following workflows also succeeded for baseline commit [`dc0da97`](https://github.com/AdelSobhyy/student-services-platform/commit/dc0da977e97507c199bc522ed25ca82e34128662): [Node service tests](https://github.com/AdelSobhyy/student-services-platform/actions/runs/50179033201), [Java quality gate](https://github.com/AdelSobhyy/student-services-platform/actions/runs/50179033011), [container build/publish and EC2 deployment](https://github.com/AdelSobhyy/student-services-platform/actions/runs/50179032984). These are historical results, not a current uptime guarantee.

The integrated PM4 pipeline succeeded on branch commit [`a698ea1`](https://github.com/AdelSobhyy/student-services-platform/commit/a698ea14809a4c2f4293b9c97487939eaab11bbe): [branch CI](https://github.com/AdelSobhyy/student-services-platform/actions/runs/50519561731) and [PR CI](https://github.com/AdelSobhyy/student-services-platform/actions/runs/50519576693). Both runs passed eight service-test jobs, the Compose smoke test and the Java/SonarQube checks; image publication and EC2 deployment were intentionally skipped outside main. Production environment configuration was verified on December 19, 2026: required reviewers enabled for all six team members and deployment restricted to main. The Kustomize overlay rendered successfully (17 Deployments, 17 Services, 10 ConfigMaps, 1 Namespace, 1 Secret); runtime Kubernetes/monitoring recording remains separate.

## Demo accounts

The user service creates these accounts on first start:

| Role | Email | Password |
| --- | --- | --- |
| Administrator | `admin@campus.edu` | `Admin123!` |
| Student | `student@campus.edu` | `Student123!` |
| Club leader | `leader@campus.edu` | `Leader123!` |
| Staff | `staff@campus.edu` | `Staff123!` |

Seed accounts use stable IDs shared by all services, so the student and club-leader demos already own seeded bookings, orders, notifications, memberships and club events. New students can register from the login screen.

## Quick start

Prerequisites: Git, Docker Desktop / Engine with Docker Compose v2, and optionally Node.js 24 + npm, Maven + Java 21 for local tests. Clone the repository and run commands from its root.

```sh
git clone https://github.com/AdelSobhyy/student-services-platform.git
cd student-services-platform
```

```sh
docker compose up --build
```

Open <http://localhost:8080> for the frontend. The services are also published on localhost:

| Service | Port | Requirements |
| --- | --- | --- |
| user-service | 3001 | FR1–FR3 |
| accommodation-service | 3002 | FR4–FR7 |
| transport-service | 3003 | FR8–FR10 |
| club-service | 3004 | FR11–FR14 |
| dining-service | 3005 | FR15–FR18 |
| communication-service | 3006 | FR19–FR22 |
| library-service | 3007 | FR23 |
| payment-service | 3008 | FR24 |

Stop the stack with `docker compose down`. Add `--volumes` only when you intentionally want to delete demo data.

## Project documentation and deployment

- [Service API contract](docs/service-api.md): endpoints for all eight services.
- [Docker, CI and operations](docs/devops.md): configuration, health checks, GHCR publishing, Jenkins and SonarQube.
- [AWS EC2 deployment](docs/aws-deployment.md): production Compose, approval stage and image rollback.
- [Kubernetes / Minikube](k8s/README.md): deployment, scaling and rollout commands.
- [Prometheus and Grafana monitoring](PM3-MONITORING.md): readiness probes, response times, dashboards and alerts.
- [Testing results and coverage](docs/testing-results.md) and [test-case mapping](docs/testing-matrix.md): recorded evidence and links to tests.

The PM4 container workflow calls the service coverage and Java/SonarQube workflows as reusable jobs, and GHCR publishing requires all checks and the database-backed smoke test to pass. Only `main` can deploy to EC2, through the `production` environment. Required reviewers must be configured in GitHub for manual approval; verify the environment before the recorded demo.

Start the app with monitoring:

```sh
docker compose -f compose.yaml -f compose.monitoring.yaml up -d --build
```

Open the app at <http://localhost:8080>, Grafana at <http://localhost:3000> (initial login `admin` / `admin`), and Prometheus at <http://localhost:9090>. Monitoring measures service readiness and HTTP probe duration. See the monitoring guide for the alert demonstration and evidence checklist.

Database initialization SQL runs only on empty volumes. When using an older checkout's databases, schema mismatches can prevent startup or API requests. Preserve those volumes and start a separate Compose project with fresh databases after stopping the previous stack:

```sh
docker compose stop
docker compose -p student-services-platform-current -f compose.yaml -f compose.monitoring.yaml up -d --build
```

Use the same project name and Compose files for subsequent `ps`, `logs`, `stop` and `down` commands. Existing data is not migrated automatically; `down --volumes` deletes the selected project's database and monitoring data.

## Kubernetes (Minikube)

Install Minikube and kubectl, start the cluster, build the nine local images and apply the root Kustomize overlay using the full commands in [k8s/README.md](k8s/README.md). The frontend is the only externally exposed NodePort; Nginx proxies API paths to internal ClusterIP services. The Minikube database Deployments do not define persistent volume claims, so database data is not guaranteed to survive database-pod replacement; the Compose setup retains database data in named volumes. Follow that guide for scaling, rolling update and rollback; do not use demo credentials outside your isolated local cluster.

## Folder structure

```text
.github/workflows/      Integrated CI/CD plus reusable test/quality workflows
frontend/               Nginx-served web application and Dockerfile
services/               Eight Node.js services, independent SQL schemas and tests
pm2-java/               Java design model, JUnit/Mockito tests, coverage configuration
k8s/                    Kubernetes Deployments, Services, ConfigMaps and Secrets
kustomization.yaml      Root deployment overlay embedding SQL initialization
monitoring/             Prometheus probes/alerts and Grafana provisioning
scripts/                Smoke tests, quality gates, deployments and local tooling
docs/                   API, architecture, testing, AWS and PM4 evidence/runbook
compose*.yaml           Local, production and monitoring Compose configurations
Jenkinsfile             Alternative Java quality pipeline
```

## Functional requirements

| Requirements | Implemented features |
| --- | --- |
| FR1 Manage Authentication | Register, login, password recovery and reset |
| FR2 Manage User Profile | View/update profile, aggregated activity history |
| FR3 Manage System Roles | Create staff accounts, assign roles, suspend/deactivate/reactivate |
| FR4 Browse Accommodations | List, filter by price/capacity/availability/building |
| FR5 Manage Housing Bookings | Book with overlap checks, cancel and release room, automatic payment |
| FR6 Manage Room Inventory | Building/room CRUD, availability and maintenance status |
| FR7 Manage Accommodation Reviews | Submit review after a completed stay, view ratings |
| FR8 Browse Transport Routes | Route and schedule browsing |
| FR9 Manage Transport Bookings | Seat booking with capacity enforcement, cancel and release |
| FR10 Manage Route | Route and schedule CRUD |
| FR11 Browse Clubs | Browse and search by category/interest |
| FR12 Manage Memberships | Join and leave clubs |
| FR13 Manage Club Events | Club-leader/admin event CRUD, joined-club event feed |
| FR14 Manage Club Approvals | Propose, approve, reject and suspend clubs |
| FR15 Browse Dining Menus | Daily menus, meal details, ingredients and nutrition |
| FR16 Manage Meal Orders | Order meals, cancel before deadline |
| FR17 Manage Kitchen Inventory | Meal CRUD, available/out-of-stock status |
| FR18 Manage Dietary Preferences | Save restrictions/allergies, highlight conflicts |
| FR19 Manage Notifications | Automatic notifications, admin broadcasts, read state |
| FR20 Manage Support Tickets | Submit, view, respond, resolve |
| FR21 Manage Analytics and Reports | Admin summary statistics and club CSV report |
| FR22 Manage System Settings | Semester dates, announcements |
| FR23 Manage Library Resources | Search, reserve printed books, download digital items, collect/cancel/return, catalog CRUD |
| FR24 Manage Payments | Pay fees, receipts, refund requests, approve/reject/issue refunds |

The exact endpoint contract is in [docs/service-api.md](docs/service-api.md).

## Architecture

The following shows Kubernetes routing; under Docker Compose the browser accesses the exposed backend API ports directly.

```mermaid
flowchart TB
  U[Student / administrator browser] --> N[Nginx frontend]
  N --> A[User] & B[Accommodation] & C[Transport] & D[Club] & E[Dining] & F[Communication] & G[Library] & H[Payment]
  A --- ADB[(User DB)]
  B --- BDB[(Accommodation DB)]
  C --- CDB[(Transport DB)]
  D --- DDB[(Club DB)]
  E --- EDB[(Dining DB)]
  F --- FDB[(Communication DB)]
  G --- GDB[(Library DB)]
  H --- HDB[(Payment DB)]
  B -. charges .-> H
  C -. charges .-> H
  E -. charges .-> H
  B -. notifications .-> F
  C -. notifications .-> F
  E -. notifications .-> F
```

```text
Browser (frontend :8080)
  ├─ user-service :3001 ─────────── user-db
  ├─ accommodation-service :3002 ── accommodation-db
  ├─ transport-service :3003 ────── transport-db
  ├─ club-service :3004 ─────────── club-db
  ├─ dining-service :3005 ───────── dining-db
  ├─ communication-service :3006 ── communication-db
  ├─ library-service :3007 ──────── library-db
  └─ payment-service :3008 ──────── payment-db
```

Each service owns its database. Services communicate through authenticated internal HTTP calls:

- payment charges/refunds for accommodation, transport and dining;
- communication notifications for bookings, orders, payments and tickets;
- user activity history aggregating peer activity feeds;
- communication analytics/report aggregating peer statistics.

Internal calls require the shared `SERVICE_TOKEN`. User requests use a signed bearer token issued by `user-service`; all services verify it with the shared `AUTH_SECRET`.

For local development the defaults in `.env.example` are used. Change `AUTH_SECRET`, `SERVICE_TOKEN`, and `DEV_DB_PASSWORD` outside local development.

## CI/CD architecture

```mermaid
flowchart LR
  P[Commit / pull request] --> B[Compose build and smoke tests]
  P --> T[8 Node service test and coverage jobs]
  P --> J[Maven / JUnit / Mockito / JaCoCo]
  J --> S[SonarQube quality gate]
  B --> G{All checks passed}
  T --> G
  S --> G
  G -->|main or develop push| R[Publish 9 images to GHCR]
  R -->|main only| V[production environment approval]
  V --> E[AWS EC2 deploy commit SHA]
  E --> Q{Readiness checks}
  Q -->|Failure| K[Restore last successful image tag]
  Q -->|Success| L[Running application]
```

The nine images use the immutable commit SHA plus the channel tag. Pull requests and feature pushes run checks without publishing/deploying. The production environment must have a required reviewer and a verified EC2 target before the demonstration. Jenkins remains an alternative for the Java quality pipeline. See [DevOps documentation](docs/devops.md) and [AWS deployment guide](docs/aws-deployment.md).

## Monitoring architecture

```mermaid
flowchart LR
  S[8 service readiness endpoints] -->|HTTP probes| B[Blackbox Exporter]
  B -->|probe metrics| P[Prometheus]
  P --> G[Grafana provisioned dashboard]
  P --> A[ServiceDown alert]
```

The monitoring overlay operates with Docker Compose; Kubernetes is demonstrated separately with Minikube.

## Tests

Run all backend suites:

```sh
npm test
```

Run syntax checks:

```sh
npm run check
```

Each service also runs its own suite with `npm test --prefix services/<service>`. Tests use `pg-mem` so they do not need a running database. The Docker test stage executes the same suites before an image can be published.

With the stack running, execute end-to-end smoke checks:

```sh
npm run smoke
```

If Docker is unavailable, `npm run dev:memory` starts all eight services with in-memory `pg-mem` databases and serves the same frontend on port 8080. Data is reset whenever that process restarts; use Compose for a persistent stack.

## PM2 Java design model

The `pm2-java` module contains the PM2 object/sequence/collaboration/state implementation model with JUnit and Mockito tests. The 202 test executions include all 105 valid/invalid rows in `transitions.csv`, manager-level tests for every state transition, and `Mockito.verify()` assertions for collaboration messages. Shared object-diagram instances live in `Fixtures.java`. Build it with:

```sh
mvn --batch-mode -f pm2-java/pom.xml clean verify
```

`verify` enforces a JaCoCo bundle minimum of 80% instruction and branch coverage. GitHub Actions uploads Surefire/JaCoCo reports and runs the SonarQube gate (coverage ≥ 80%, duplicated lines ≤ 3%); the Jenkinsfile runs the same Maven build, publishes JUnit, archives JaCoCo and enforces the same gate. See `docs/devops.md` for the CI comparison.

## Team and branches

| Member | GitHub | Requirements / service ownership by feature |
| --- | --- | --- |
| Emadaldin Mohamed | @engemadmohamed | FR1–FR4 — user and accommodation browsing |
| Youssef Hesham | @yousefmohamed90 | FR5–FR8 — accommodation bookings/inventory/reviews and transport browsing |
| Marwan Tamer | @Marwantamer4444 | FR9–FR12 — transport bookings/routes and club browsing/membership |
| Adel Sobhy | @AdelSobhyy | FR13–FR16 — club events/approvals and dining menus/orders |
| Mohamed Essam | @mohamedessam91011 | FR17–FR20 — dining inventory/preferences and communication notifications/tickets |
| Youssef Mohamed | @yy0446419-lab | FR21–FR24 — communication analytics/settings, library and payments |

Service ownership is mapped from the existing functional-requirement allocation; services shared across requirement ranges have multiple contributors.

- `main`: stable code, changes through reviewed pull requests.
- `develop`: integration branch.
- `feature/<service-name>`: per-service feature branch.
- Feature pull requests target `develop`; releases target `main`.

Jira board: <https://youseff0hishodent.atlassian.net/jira/software/projects/SSP/boards/34>


## Sprint reports and final submission

- [Jira board](https://youseff0hishodent.atlassian.net/jira/software/projects/SSP/boards/34)
- [Sprint 12 burndown (final sprint)](https://youseff0hishodent.atlassian.net/jira/software/projects/SSP/boards/34/reports/burndown?source=overview): 11 story points committed, 11 completed, 0 remaining; no scope changes. Planned Jan 7 – Jan 14, 2027.
- Earlier burndowns: [Sprint 9](https://youseff0hishodent.atlassian.net/jira/software/projects/SSP/boards/34/reports/burndown?source=overview) (13/13), Sprint 10 (11/11), Sprint 11 (11/11). All sprints are documented in [sprint evidence](docs/pm4-sprints.md).
- [Velocity report](https://youseff0hishodent.atlassian.net/jira/software/projects/SSP/boards/34/reports/velocity): all twelve sprints are closed. Total completed = 146 story points; average velocity = 12.17 story points per sprint.
- [PM4 submission checklist and recording plan](docs/pm4-demo.md).
- Release `v1.0.0` and source ZIP: [release page](https://github.com/AdelSobhyy/student-services-platform/releases/tag/v1.0.0) · [source archive](https://github.com/AdelSobhyy/student-services-platform/archive/refs/tags/v1.0.0.zip). GitHub generates the source ZIP for the exact tagged commit; this later Jira reconciliation is documented on main.
- Combined team demo video: [Watch the PM4 team demo (OneDrive)](https://aiuedueg-my.sharepoint.com/:v:/g/personal/adel_abdelhamid_2024_aiu_edu_eg/IQCkY9WW--NOS61cf5zEU3r0AVk85ig-1cLEZUbx_AAFKN4?nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJPbmVEcml2ZUZvckJ1c2luZXNzIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXciLCJyZWZlcnJhbFZpZXciOiJNeUZpbGVzTGlua0NvcHkifX0&e=14Oo0Y).
