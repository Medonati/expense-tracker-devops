# Monitoring and Observability Configuration

This directory contains configuration for a Prometheus, Node Exporter and Grafana monitoring stack, together with alert rules and scrape targets.

## Files

| File | Purpose |
|---|---|
| `compose.yml` | Defines Prometheus, Node Exporter and Grafana services |
| `prometheus.yml` | Prometheus scrape interval, rule file and scrape jobs |
| `alert-rules.yml` | Alert rule definitions |
| `alert-rules.test.yml` | Prometheus alert-rule test cases |

## Components

- **Prometheus** collects and stores metrics. The configuration includes scrape jobs for Prometheus itself, Node Exporter and the Expense Tracker backend metrics endpoint.
- **Node Exporter** exposes host-level metrics.
- **Grafana** provides a metrics visualization service.
- **Backend instrumentation** exposes a `/metrics` endpoint for Prometheus to scrape.

The configuration also contains a Kubernetes-lab backend target. That target is environment-specific and should be checked against the current host/cluster networking before relying on it.

## Starting the combined stack

The repository helper script starts the root application Compose file together with this monitoring Compose file:

```bash
./scripts/start-stack.sh
```

The monitoring Compose configuration expects the external Docker network and named volumes declared in the file to exist. The helper combines it with the root Compose project; running the monitoring Compose file alone may require those dependencies to be created first.

After startup, the configured service ports are:
- Prometheus: `http://localhost:9090`
- Node Exporter: `http://localhost:9100`
- Grafana: `http://localhost:3002`

These are local endpoints and are available only when the services are running and the host ports are free.

## Operational notes

The Compose file uses mutable `latest` image tags. For repeatable deployments, pin tested image versions. Review host bind mounts and external volume/network names for the target environment.

Configuration in this directory is not proof that monitoring is currently running or that every target is healthy. Verify Prometheus target status and Grafana data sources in the active lab.
