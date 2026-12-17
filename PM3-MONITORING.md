# PM3 - Prometheus and Grafana (15 marks)

This monitoring overlay is for the Student Services Platform repository (`compose.yaml`). It does not change application code, containers, databases, or business logic. It collects application readiness and HTTP probe response times for all eight existing Node.js services using Blackbox Exporter and Prometheus. The dashboard and Prometheus datasource are provisioned automatically in Grafana; alert evaluation takes place in Prometheus.

## Run locally

1. The monitoring files are included in this checkout. Start Docker Desktop in Linux-container mode.
2. In PowerShell, from the repository root:

   If the app is already running with a custom project name, add the same `-p` option to every command below. For the current local stack, use `docker compose -p student-services-platform-current -f compose.yaml -f compose.monitoring.yaml ...` so monitoring joins the running application's network and uses its existing databases.

   ```powershell
   docker compose -f compose.yaml -f compose.monitoring.yaml config --quiet
   docker compose -f compose.yaml -f compose.monitoring.yaml up -d --build
   docker compose -f compose.yaml -f compose.monitoring.yaml ps
   ```

3. Open Prometheus at http://localhost:9090 and Grafana at http://localhost:3000. On branches that include the frontend (such as the tested `main` version), the application is at http://localhost:8080.
4. On first Grafana login, use `admin` / `admin` and set a new password. Open the provisioned dashboard directly: http://localhost:3000/d/ssp-pm3-monitoring . No datasource or panel setup is required.
5. Inspect http://localhost:9090/targets and run `probe_success{job="student-services"}` in the Prometheus query editor. Expect eight results with value 1 when all services are ready. `up` reports the exporter scrape, not service availability.

## Test the alert (local demonstration only)

First ensure all eight services are UP. Deliberately stop Transport Service:

```powershell
docker compose -f compose.yaml -f compose.monitoring.yaml stop transport-service
```

Watch the dashboard and http://localhost:9090/alerts. The readiness metric becomes 0; ServiceDown should move from Pending to Firing after 30 seconds of failed probes (allow 45–60 seconds for scraping and evaluation). Other services can also become unready if they depend on Transport Service. A 5xx readiness result is also a failure. The alert is evaluated and displayed in Prometheus; no external email/notification receiver is configured.

Restore the service and wait for readiness:

```powershell
docker compose -f compose.yaml -f compose.monitoring.yaml start transport-service
```

Once the service is healthy, the alert should return to Inactive and the dashboard update. Do not use `down -v` unless you intend to delete stored data.

## Evidence to capture

- Running Docker containers (`docker compose ... ps`).
- Prometheus Targets and probe results (8 successful services).
- Grafana dashboard before the failure (all services ready).
- Grafana dashboard during the failure and Prometheus ServiceDown alert in Firing state.
- Restored Grafana dashboard and Inactive alert.

## Report description (use after executing and verifying)

The monitoring stack uses Blackbox Exporter to probe each service's `/ready` endpoint. Prometheus scrapes probe metrics every five seconds and evaluates alert rules. Grafana displays service readiness, HTTP response codes, response times, recent availability, Prometheus scrape status, and active alerts. A ServiceDown alert fires when a service readiness probe consistently fails for 30 seconds. A separate warning detects missing exporter scrape data. The monitoring overlay runs on the existing Docker Compose backend network. This implementation measures external application readiness rather than CPU, memory or internal request counts. If the Kubernetes deployment is used for the final system, equivalent monitoring targets must be configured using its Kubernetes Service names and ports.
