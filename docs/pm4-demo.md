# PM4 — combined team demo and submission runbook

CSE454 Advanced Software Engineering, Project Milestone 4. Submit one combined video of **10 minutes maximum** with all six team members speaking, the working features and code, recorded CI/CD, Kubernetes scaling/rollout/rollback, and monitoring. The team-supplied video is available at [Watch the PM4 team demo (OneDrive)](https://aiuedueg-my.sharepoint.com/:v:/g/personal/adel_abdelhamid_2024_aiu_edu_eg/IQCkY9WW--NOS61cf5zEU3r0AVk85ig-1cLEZUbx_AAFKN4?nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJPbmVEcml2ZUZvckJ1c2luZXNzIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXciLCJyZWZlcnJhbFZpZXciOiJNeUZpbGVzTGlua0NvcHkifX0&e=14Oo0Y). The runbook below remains the recording plan; video content, duration and teaching-team viewing access have not been independently verified.

## Pre-recording checklist

- Confirm the final commit/PR is reviewed, the full integrated GitHub Actions workflow is green on its branch, and the production environment's required reviewer is configured (Settings → Environments → production). Use a reviewer who is allowed to approve the deployment.
- Confirm the existing AWS EC2 instance is running, its public address matches EC2_HOST, and the team IP and SSH access remain correctly restricted. Do not expose production credentials, GitHub secrets, access keys, or actual personal records in the video.
- Use demo accounts and seed data on localhost. Start Compose with monitoring and confirm that all eight services are ready.
- Start Minikube, build the nine images and apply the root Kustomize overlay using [Kubernetes instructions](../k8s/README.md). Have v2 of user-service built before the rolling update. Check that all deployments are Ready. The Minikube demo does not define database PVCs; its database pods should not be restarted for this recording.
- Prepare GitHub Actions, GHCR, browser application, Grafana, Prometheus, Kubernetes terminal and code editor in separate tabs. Record the new commit and pipeline in chronological order; cut long wait times (do not substitute a different commit's run). For the final team video, keep actual evidence visible and trim pauses.
- Record only successful, observed demonstrations. If a failure occurs, diagnose, then retry and record the genuine result.

## Suggested timeline (9:45 total, 15-second safety margin)

| Time | Speaker | Capture and narration |
| --- | --- | --- |
| 0:00–0:55 | Emadaldin Mohamed (FR1–4) | Introduce the platform and eight services. Sign in as student, open profile, browse accommodation. Show user-service route/test or SQL schema. |
| 0:55–1:45 | Youssef Hesham (FR5–8) | Book accommodation, show confirmation/payment or booking list and cancellation; show a room inventory or transport route. Open accommodation-service's relevant endpoint/test and explain overlap checks. |
| 1:45–2:35 | Marwan Tamer (FR9–12) | Select transport schedule, reserve seat and show booking; browse and join a club. Explain capacity and membership logic in transport/club service code. |
| 2:35–3:35 | Adel Sobhy (FR13–16) | Sign in as club leader, create/view event; show admin approval screen if available. Browse dining menu and place/cancel an eligible meal order. Explain club event and dining order routes and inter-service payment/notification calls. |
| 3:35–4:25 | Mohamed Essam (FR17–20) | Show staff meal inventory, dietary preferences, notifications and support ticket. Explain role checks or how communication service delivers notifications. |
| 4:25–5:15 | Youssef Mohamed (FR21–24) | Show admin analytics/system settings; library search/reservation and payment receipt/refund screen. Explain library/payment database ownership. |
| 5:15–7:05 | Adel Sobhy / designated CI owner | Record new commit → checks → SonarQube gate → nine GHCR images → waiting for production approval → permitted reviewer approves → EC2 deployment/health checks → deployed frontend. |
| 7:05–8:25 | Marwan Tamer / designated Kubernetes owner | Show running Minikube deployments and services, scale user-service to 3, show Ready replicas, roll to v2, show rollout status/history, undo, verify restored tag. |
| 8:25–9:15 | Mohamed Essam / designated monitoring owner | Open Grafana provisioned dashboard, show eight ready targets and HTTP response times; use Prometheus probe status. Optionally show already recorded local alert/recovery with timestamps. |
| 9:15–9:45 | Emadaldin Mohamed / team | Show architecture, Jira sprint reports with their actual status, GitHub repo and explain submission items. |

## Script prompts (adapt to what is shown)

- Emadaldin: “Our Student Services Platform centralizes campus services. The frontend connects to eight separate Express microservices, with a database per service. I implement authentication, profile, roles and accommodation browsing. Here is the signed-in student's profile and the filtered housing catalog. The server verifies the bearer token and role before serving protected requests.”
- Youssef Hesham: “I cover accommodation bookings, rooms, reviews and transport browsing. Here I select a vacant room and create a booking. The backend checks dates and availability, then coordinates the payment service. A booking appears in the student's activity; cancelling an eligible booking releases the room.”
- Marwan: “I cover transport bookings, route management and club browsing/membership. The transport service checks route capacity before confirming a seat. The club service stores membership separately, so the student's club list updates after joining.”
- Adel: “My features are FR13 through FR16: club event management and approvals, dining menu and orders. A club leader can manage events, and a student sees events for joined clubs. The dining service shows meals and lets students order; it coordinates payment and notification services. Here is the service route and the validation logic.”
- Mohamed Essam: “I cover inventory, preferences, notifications and support tickets. Staff controls meal availability, and student preferences identify relevant meal conflicts. The communication service stores notifications and ticket messages and applies role checks.”
- Youssef Mohamed: “My features include administrative analytics/settings, library catalog and payments. Here are library search and reservation, and a receipt or refund request. Each service has a PostgreSQL database; the communication analytics service aggregates peer information without sharing their databases.”
- CI owner: “This new commit is the exact version we are demonstrating. All eight service test jobs, Compose smoke tests and Java/SonarQube quality checks must pass before the images are published. The images are tagged by commit SHA. The production environment waits for a reviewer before EC2 deployment. Once approved, the deployment script pulls the same tag and checks readiness, rolling back images if startup fails.”
- Kubernetes owner: “Minikube runs a separate local deployment. The frontend is a NodePort; backend services are ClusterIP resources. We can change the desired replicas and Kubernetes reconciles them. A rolling update replaces pods while keeping a Ready replica; rollout history allows us to restore the previous image.”
- Monitoring owner: “Blackbox Exporter probes each service's readiness URL. Prometheus collects results and Grafana visualizes readiness and response times. An unavailable service triggers an alert after the configured duration. The dashboard measures external readiness, not CPU or memory utilization.”

## CI/CD recording requirements

1. Before recording, verify that a new main commit is allowed and the production reviewer setting exists. Make a genuine small, reviewed change, such as a documentation improvement, on a feature branch. Record the commit hash and merge into main only when the checks pass and the team approves.
2. Open Actions → **Build test and publish containers** for that main commit. Show the service test matrix, Compose smoke, Java tests and SonarQube status. Show GHCR publishing of all nine images under that hash.
3. Capture the waiting deployment job and the reviewer approval. Do not approve before recording that gate. If no required reviewer is configured, configure it with authorized team members before the demo.
4. Capture the Deploy to AWS EC2 job's final success and deployment readiness lines. Open the live application from the restricted team network, and repeat a non-destructive feature check. Do not show SSH credentials or environment file.
5. Note the run URL, commit SHA, deployment result and reviewer evidence. Record upload time and exact video URL in README after the video exists.

## Kubernetes recording commands

From the repository root, after startup using the Kubernetes guide:

```powershell
kubectl get deployments,pods,services -n student-services
kubectl scale deployment user-service --replicas=3 -n student-services
kubectl rollout status deployment/user-service -n student-services --timeout=180s
kubectl get pods -l app=user-service -n student-services
minikube image build -t ssp-user:v2 services/user-service
kubectl set image deployment/user-service user-service=ssp-user:v2 -n student-services
kubectl rollout status deployment/user-service -n student-services --timeout=180s
kubectl rollout history deployment/user-service -n student-services
kubectl rollout undo deployment/user-service -n student-services
kubectl rollout status deployment/user-service -n student-services --timeout=180s
kubectl get deployment user-service -n student-services -o jsonpath='{.spec.template.spec.containers[0].image}'
kubectl scale deployment user-service --replicas=1 -n student-services
```

Build v2 before recording if time is tight. An unchanged source rebuilt under a new tag demonstrates Kubernetes image replacement, not a functional code update. For a code update, build v2 from a separately verified revision. Show the actual previous image after rollback; don't assume the deployment history if the cluster was reused.

## Monitoring recording commands

```sh
docker compose -f compose.yaml -f compose.monitoring.yaml up -d --build
docker compose -f compose.yaml -f compose.monitoring.yaml ps
```

Open http://localhost:3000/d/ssp-pm3-monitoring (Grafana) and http://localhost:9090 (Prometheus). Query `probe_success{job="student-services"}`. Eight successful probes should give value 1. For an optional local-only alert demo, follow [PM3 monitoring guide](../PM3-MONITORING.md) and restore the stopped service. Never stop a production service for recording.

## Final release and Canvas checklist

- [x] Add the team-supplied demo video link to the final README, alongside the sprint reports.
- [ ] Verify full CI/CD on final main commit, including approval and live readiness.
- [ ] Verify Kubernetes scaling, rolling update and rollback, and monitoring dashboard.
- [ ] Create GitHub release tagged `v1.0.0` at the verified main commit. Download GitHub's generated **Source code (zip)** archive from the release. Do not tag an unreviewed or unverified branch. A released source ZIP remains fixed; if the teaching team requires the video link inside that archive too, coordinate a new verified release rather than silently moving the tag.
- [x] Record the supplied OneDrive demo link: [Watch the PM4 team demo (OneDrive)](https://aiuedueg-my.sharepoint.com/:v:/g/personal/adel_abdelhamid_2024_aiu_edu_eg/IQCkY9WW--NOS61cf5zEU3r0AVk85ig-1cLEZUbx_AAFKN4?nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJPbmVEcml2ZUZvckJ1c2luZXNzIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXciLCJyZWZlcnJhbFZpZXciOiJNeUZpbGVzTGlua0NvcHkifX0&e=14Oo0Y).
- [ ] Confirm video duration is ≤10 minutes and the teaching team has viewing access; include the same link on Canvas.
- [ ] Every member submits the same video link, repository link, and exact release source ZIP on Canvas.
