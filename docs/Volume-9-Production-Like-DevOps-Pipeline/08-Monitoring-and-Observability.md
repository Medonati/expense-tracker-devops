# 08 — Monitoring and Observability

## 1. Introduction

Monitoring and observability are essential parts of a production-like DevOps environment.

A successful deployment does not guarantee that an application will continue operating correctly. Applications can experience container failures, resource constraints, database connectivity problems, and service interruptions.

Monitoring helps identify these issues, while observability provides information that helps engineers understand their causes.

For the Expense Tracker project, monitoring and observability form part of the operational layer of the production-like pipeline.

## 2. Monitoring Versus Observability

Although closely related, monitoring and observability serve different purposes.

**Monitoring** involves collecting and tracking system metrics to identify abnormal behaviour and potential failures.

**Observability** involves using available telemetry, including metrics, logs, and traces, to investigate and understand system behaviour.

The three main observability signals are:

| Signal | Purpose | Example |
|---|---|---|
| Metrics | Measure system performance and health | CPU usage, memory usage, request rate |
| Logs | Record events and application activity | Application errors, database connection messages |
| Traces | Follow requests across application components | A request travelling from frontend to backend |

Together, these signals provide a clearer understanding of application behaviour.

## 3. Prometheus for Metrics Collection

Prometheus is an open-source monitoring system used to collect and store time-series metrics.

In a Kubernetes environment, Prometheus can monitor application and infrastructure components by collecting metrics from configured targets.

Examples of useful monitoring metrics include:

- CPU and memory utilisation.
- Pod availability and restarts.
- Kubernetes Deployment replica availability.
- Application request rates.
- Application response times.
- HTTP error rates.

These metrics help identify performance degradation and operational issues.

## 4. Grafana for Monitoring Dashboards

Grafana provides dashboards for visualising metrics collected from monitoring systems such as Prometheus.

Instead of manually examining individual metric values, engineers can use dashboards to understand system behaviour.

Useful dashboard views for this project would include:

- Kubernetes Pod health.
- Backend and frontend availability.
- CPU and memory utilisation.
- Container restarts.
- Application request performance.
- Error rates.

Grafana makes it easier to identify unusual patterns and monitor application health over time.

## 5. Application Logs and Troubleshooting

Logs provide information about events occurring inside application containers.

During the backend deployment exercises, application logs were useful in confirming that the server started and successfully connected to MongoDB.

Example log messages included:

```text
Server is listening on port 3000
MongoDB Connected to mongodb
Database connection established successfully.
```

Kubernetes provides commands for retrieving application logs:

```bash
kubectl logs <pod-name> -n default
```

For containers that have restarted, previous container logs can be inspected using:

```bash
kubectl logs <pod-name> -n default --previous
```

Logs help engineers investigate application startup failures, database connectivity problems, and container restarts.

## 6. Alerting and Operational Awareness

Monitoring becomes more useful when important failures generate alerts.

Examples of conditions that could trigger alerts include:

- Backend or frontend Pods becoming unavailable.
- Kubernetes Deployments failing to maintain the desired replica count.
- Repeated container restarts.
- High CPU or memory utilisation.
- Increased application error rates.
- Database connectivity failures.

Alerts help engineers identify problems before they significantly affect application availability.

## 7. Conclusion

Monitoring and observability extend DevOps beyond deployment by providing visibility into application and infrastructure behaviour.

Prometheus can collect metrics, Grafana can visualise those metrics, application logs can support troubleshooting, and alerting can notify engineers when operational conditions require attention.

The deployment exercises demonstrated the importance of Kubernetes status information and application logs when investigating backend startup and database connectivity issues.

Prometheus targets, Grafana dashboards, and alert rules should be verified against the actual monitoring configuration before being documented as completed implementation evidence.