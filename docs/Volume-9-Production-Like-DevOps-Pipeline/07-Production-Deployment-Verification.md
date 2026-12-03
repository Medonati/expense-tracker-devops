# 07 — Production Deployment Verification

## 1. Introduction

A successful CI pipeline does not automatically mean that an application is running correctly.

After deployment, we must verify that Kubernetes has received the desired configuration, the application containers are running, the required replicas are available, and the application endpoints are responding correctly.

In this project, deployment verification involves Argo CD, Kubernetes Deployments, Pods, Services, and application health endpoints.

## 2. Verifying Argo CD Synchronization

The first step is to confirm that Argo CD has reconciled the latest GitOps configuration.

The two important application statuses are:

- **Synced:** The live Kubernetes resources match the desired configuration in Git.
- **Healthy:** The application resources are reporting the expected operational health.

To inspect the Argo CD Application:

```bash
kubectl get application expense-tracker -n argocd
```

The expected result after a successful reconciliation is:

- Sync status: `Synced`
- Health status: `Healthy`

During the project, we observed `OutOfSync` while Git and the live cluster differed. After the synchronization issue was resolved, the applications returned to `Synced` and `Healthy`.

## 3. Verifying Kubernetes Deployments

After Argo CD synchronization, we verify that Kubernetes has successfully deployed the application components.

Run:

```bash
kubectl get deployments -n default
```

This displays the desired, available, and ready replica counts.

During the project, the backend Deployment was configured with two replicas and eventually reported:

```text
READY   UP-TO-DATE   AVAILABLE
2/2     2            2
```

This confirmed that both backend replicas were available.

## 4. Verifying Pod Status

Deployments manage Pods, so we also inspect the individual Pods.

Run:

```bash
kubectl get pods -n default -o wide
```

During verification, the following application components were observed:

- Frontend Pods: two replicas running.
- Backend Pods: two replicas running.
- MongoDB Pod: one replica running.

The application Pods eventually reached `Running` status and reported their containers as ready.

Pod status is important because a Deployment may exist even when its containers are failing to start or becoming unhealthy.

## 5. Verifying Application Health and Readiness

Kubernetes uses health probes to determine whether application containers can start, should receive traffic, and need restarting.

The backend application uses two endpoints:

| Endpoint | Purpose | Expected response |
|---|---|---|
| `/health` | Checks whether the application server is responding | HTTP 200 |
| `/ready` | Checks whether the application is ready to serve database-dependent requests | HTTP 200 when ready; HTTP 503 when not ready |

During the initial readiness test, `/health` returned HTTP 200 while `/ready` returned HTTP 503 because the database was not yet ready.

After the backend connected successfully to MongoDB, both endpoints returned HTTP 200.

This demonstrated the difference between application health and application readiness.

## 6. Troubleshooting Deployment Startup

During the backend scaling exercise, Kubernetes reported startup probe failures:

```text
Startup probe failed:
Get "http://10.244.0.29:3000/health":
connect: connection refused
```

The container was subsequently restarted by Kubernetes.

Later logs confirmed that the backend server started successfully, connected to MongoDB, and established its database connection.

The backend Deployment eventually reached `2/2` ready replicas.

This exercise demonstrated why deployment verification must include more than checking whether a Pod exists.

When a container fails to start, useful diagnostic commands include:

```bash
kubectl describe pod <pod-name> -n default
```

```bash
kubectl logs <pod-name> -n default
```

```bash
kubectl get events -n default --sort-by=.metadata.creationTimestamp
```

These commands help identify probe failures, container restarts, application errors, and other deployment events.

The exact root cause of the initial startup delay was not established, so it should not be attributed to a specific application or infrastructure issue without further evidence.

## 7. Verifying Deployment Rollouts

Kubernetes provides rollout commands to confirm that Deployments have completed successfully.

For the backend:

```bash
kubectl rollout status deployment/backend -n default
```

For the frontend:

```bash
kubectl rollout status deployment/frontend -n default
```

A successful rollout confirms that Kubernetes has completed the requested Deployment update.

## 8. Conclusion

Deployment verification confirms that the application has moved beyond a successful build and GitOps synchronization into a functioning Kubernetes environment.

During this project, we verified Argo CD synchronization, frontend and backend Pod status, backend replica availability, database connectivity, and application health and readiness responses.

We also encountered and investigated startup probe failures before the backend replicas became healthy.

These checks provide operational evidence that the release has been deployed successfully and help identify problems that may not be visible from the Jenkins pipeline alone.