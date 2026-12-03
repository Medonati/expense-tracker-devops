# 09 — Failure Handling and Recovery

## 1. Introduction

Failures are inevitable in software delivery. A production-like DevOps pipeline must therefore provide mechanisms for detecting problems, investigating their causes, and restoring the application to a healthy state.

In this project, failure handling involves Jenkins pipeline execution, Docker image publishing, GitOps synchronization, Kubernetes deployments, application health checks, and database connectivity.

The objective is not simply to make deployments succeed, but to understand how to respond when something goes wrong.

## 2. Common Failure Scenarios

The following are potential failure points across the delivery pipeline:

| Component | Possible failure | Investigation |
|---|---|---|
| Jenkins | Build or test failure | Inspect pipeline console output |
| Docker | Image build failure | Inspect Docker build output |
| Amazon ECR | Authentication or push failure | Verify AWS credentials and repository access |
| GitOps | Application becomes OutOfSync | Compare Git configuration with live resources |
| Kubernetes | Pod fails to start | Inspect Pod events and container logs |
| Application | Health check fails | Inspect application logs and health endpoints |
| MongoDB | Database connection failure | Verify database availability and application connectivity |

## 3. Jenkins Pipeline Failure Investigation

When a Jenkins pipeline fails, the first step is to identify the stage where execution stopped.

The Jenkins console output provides details about the command that failed and the associated error.

For example, dependency installation, syntax validation, automated tests, Docker builds, and image publishing should be investigated independently.

A failed test should be resolved before treating the resulting image as a release candidate.

## 4. GitOps Synchronization Problems

During the GitOps exercises, the Expense Tracker application was observed in an `OutOfSync` state.

This indicated that the live Kubernetes configuration differed from the desired configuration stored in Git.

The issue was investigated and the synchronization state was subsequently corrected.

With automated synchronization enabled, Argo CD can reconcile detected Git changes without requiring an administrator to initiate each deployment manually.

However, automated synchronization does not guarantee that an invalid manifest or an unsuccessful application rollout will become healthy. Those failures still require investigation.

## 5. Kubernetes Startup Probe Failures

During the backend scaling exercise, Kubernetes reported startup probe failures:

```text
Startup probe failed:
Get "http://10.244.0.29:3000/health":
connect: connection refused
```

The backend container was restarted after failing its startup probe.

The investigation involved examining Pod events and application logs.

Subsequent logs confirmed that the backend server started, connected to MongoDB, and established its database connection.

The backend Deployment eventually reached two available replicas.

The exact cause of the initial startup delay was not conclusively established.

This exercise demonstrated the importance of investigating probe failures rather than assuming that every container restart is caused by an application code defect.

## 6. Useful Kubernetes Troubleshooting Commands

Inspect Pod status:

```bash
kubectl get pods -n default
```

Inspect Pod events and configuration:

```bash
kubectl describe pod <pod-name> -n default
```

Inspect current container logs:

```bash
kubectl logs <pod-name> -n default
```

Inspect logs from a previous container instance:

```bash
kubectl logs <pod-name> -n default --previous
```

Inspect recent Kubernetes events:

```bash
kubectl get events -n default \
  --sort-by=.metadata.creationTimestamp
```

Check Deployment rollout status:

```bash
kubectl rollout status deployment/backend -n default
```

These commands help identify startup failures, probe issues, container restarts, and unsuccessful rollouts.

## 7. Recovery and Rollback Considerations

A recovery process should restore the application to a known-good state while preserving the GitOps source of truth.

Important recovery practices include:

- Identify the last known-good application release.
- Verify that its Docker images are still available in Amazon ECR.
- Correct the underlying configuration or application problem.
- Revert or update the desired Kubernetes configuration in Git when necessary.
- Allow Argo CD to reconcile the corrected configuration.
- Verify Deployment readiness, Pod health, and application endpoints.

For GitOps-managed applications, recovery should normally be performed through Git rather than making permanent manual changes directly to Kubernetes resources.

A rollback procedure should be tested and documented before being relied upon in a production environment.

## Operational Finding: Node Instability and Workload Recovery

### Incident Summary

During deployment validation, the backend experienced repeated `CrashLoopBackOff` conditions, while the frontend and MongoDB workloads remained operational.

Investigation revealed intermittent instability in the Minikube environment, including:

- Repeated transitions between `NodeReady` and `NodeNotReady`.
- Kubernetes API server health-check failures.
- ConfigMap and Secret cache synchronization timeouts.
- ECR image-pull authentication errors.
- Backend startup probe failures caused by connection refusal on port 3000.

### Workload Impact

The backend was more visibly affected because its containers repeatedly failed startup health checks and restarted.

The frontend replicas remained operational, while MongoDB continued running independently.

The backend had no configured CPU or memory requests and limits, whereas the frontend had explicit resource requests and limits.

### Root Cause Assessment

The evidence points to intermittent Minikube node and control-plane instability as a significant contributing factor.

The backend's startup probe failures and Kubernetes cache synchronization errors occurred during periods of node instability.

However, resource exhaustion was not conclusively established. At the time of node inspection, MemoryPressure, DiskPressure and PIDPressure were all reported as False.

The ECR authentication issue was also identified as a separate operational concern.

### Recovery and Final Validation

Following recovery of the Minikube control plane and node:

- Both backend replicas returned to `Running` and `Ready`.
- Both frontend replicas remained `Running` and `Ready`.
- MongoDB remained `Running` and `Ready`.
- Argo CD reported both `expense-tracker` and `expense-tracker-helm` as `Synced` and `Healthy`.

The backend retained historical restart counts of 12 and 21 respectively.

### Lessons Learned

1. A workload failure does not always originate from application code.
2. Kubernetes node and control-plane health directly affect workload reliability.
3. Liveness, readiness and startup probes must be understood when diagnosing container restarts.
4. Resource requests and limits help Kubernetes manage workload resources.
5. Historical restart counts provide important operational evidence even when pods are currently healthy.
6. Image registry authentication and Kubernetes API synchronization should be investigated separately from application failures.

**Operational conclusion:** The application workloads recovered successfully. Intermittent Minikube infrastructure instability remains a known limitation of the development environment and should not be misrepresented as a confirmed application defect.

## 8. Conclusion

Failure handling is an important part of operating a reliable DevOps pipeline.

The project provided practical troubleshooting experience through GitOps synchronization issues and Kubernetes startup probe failures.

By examining Jenkins output, Argo CD application status, Kubernetes events, Pod logs, and application health endpoints, engineers can identify where failures occur and determine the appropriate recovery action.

These practices help make deployments more predictable and improve the ability to recover from operational problems.