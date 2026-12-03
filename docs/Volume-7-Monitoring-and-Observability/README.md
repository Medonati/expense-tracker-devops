# Volume 7 — Monitoring and Observability

## Overview

This volume documents how the Expense Tracker application and its supporting environment can be observed using logs, health signals and metrics. It explores the role of monitoring after an application has been containerized and deployed.

The work covers monitoring fundamentals, application and container health, Prometheus metrics collection, Grafana visualization, alerting and investigation of operational signals.

## Objectives

- Understand the difference between monitoring and observability.
- Use application logs and health endpoints when investigating failures.
- Inspect container and host resource behaviour.
- Configure Prometheus scrape jobs and rule files.
- Expose and collect application metrics.
- Use Grafana to visualize collected metrics.
- Understand alert rules and incident investigation.
- Connect Kubernetes workload observations with application-level signals.

## Monitoring architecture

The repository's monitoring configuration includes Prometheus, Node Exporter and Grafana. Prometheus is configured to scrape itself, Node Exporter and the Expense Tracker backend metrics endpoint. A further scrape target is specific to the Kubernetes lab network.

```text
Expense Tracker backend ---- /metrics ----+
                                          |
Node Exporter ----------------------------+--> Prometheus
                                          |        |
Prometheus self-scrape -------------------+        |
                                                   v
                                               Grafana
                                                   |
                                                   v
                                           Dashboards / analysis

Alert rules are loaded by Prometheus configuration.
```

## Topics covered

The volume's chapters cover:

1. Observability fundamentals.
2. Application logs and errors.
3. Application and container health.
4. Metrics and resource monitoring.
5. Prometheus configuration and scraping.
6. Application metrics and Grafana dashboards.
7. Alerting and incident investigation.
8. Kubernetes integration and volume closure.

See the individual chapter files in this directory for implementation details, commands, observations and screenshots.

## Repository configuration

The active configuration files are maintained under the repository's `monitoring/` directory:

| File | Purpose |
|---|---|
| `monitoring/compose.yml` | Prometheus, Node Exporter and Grafana services |
| `monitoring/prometheus.yml` | Scrape configuration and rule-file reference |
| `monitoring/alert-rules.yml` | Alert rule definitions |
| `monitoring/alert-rules.test.yml` | Alert rule test cases |

The [monitoring component guide](../../monitoring/README.md) describes the combined Compose startup helper, expected external network/volume dependencies and local service ports.

## Operational boundaries

Configuration files and completed exercises are evidence of implementation work; they do not prove that monitoring services are currently running or that every target is healthy. Verify Prometheus target status, rule evaluation, Grafana data sources and dashboard behaviour in the active environment.

The Kubernetes scrape target is lab-network-specific and should be checked before reuse. The Compose configuration uses external named volumes and an external network; the required dependencies must exist.

## Key engineering lessons

- A running container does not automatically mean the application is healthy.
- Health endpoints and metrics answer different operational questions.
- Metrics need useful labels, meaningful scrape targets and interpretation.
- Alert rules should be evaluated and tested, not merely written.
- A dashboard is useful only when its data source and queries are valid.
- Monitoring signals help investigation but do not independently prove root cause.
- Observability in a local lab is not equivalent to a production monitoring service with durable alert delivery and operational ownership.

## Outcome

**Volume 7 — Monitoring and Observability: Completed.**

The volume established practical experience with Prometheus configuration, application and host metrics, Grafana visualization, alert rules and monitoring-based investigation. It provides the observability foundation used by the later GitOps and production-like pipeline work.
