# 02 — Application Startup and Health Lifecycle

## 1. Introduction

A reliable application must communicate its operational state to the infrastructure running it.

In a Kubernetes environment, it is not enough for a container to be running. Kubernetes must also determine whether the application has started, whether it is healthy, and whether it is ready to receive traffic.

During the Expense Tracker production-like pipeline work, we revisited the backend startup sequence and its health-check design.

The objective was to separate HTTP server startup from database readiness and ensure that Kubernetes could distinguish between a running application and one that was ready to serve database-dependent requests.

This document records the design, implementation evidence, automated tests and Kubernetes observations from that work.

## 2. The Original Startup Behaviour

The earlier backend startup sequence coupled HTTP server startup to the MongoDB connection.

The application attempted to establish a database connection before starting the HTTP server.

Conceptually, the sequence was:

```text
Application starts
       |
       v
Connect to MongoDB
       |
       +------ Connection fails
       |             |
       |             v
       |       Process exits
       |
       v
Database connection succeeds
       |
       v
Start HTTP server
       |
       v
Application listens for requests
```

This created a dependency between database availability and HTTP server startup.

If MongoDB was unavailable or slow to respond, the HTTP server could remain unavailable during that period.

The earlier database connection implementation also included process termination when the connection failed.

This behaviour made it difficult for the application to expose its own health state independently of database connectivity.

## 3. The Startup Design Change

The backend startup sequence was redesigned to allow the HTTP server to start independently of the database connection becoming ready.

The new design separates two responsibilities:

1. Starting the HTTP server.
2. Establishing and maintaining database readiness.

The intended sequence is:

```text
Application starts
       |
       v
Start HTTP server
       |
       v
Server listens on port 3000
       |
       +----------------------+
       |                      |
       v                      v
 /health responds       Connect to MongoDB
                              |
                         +----+----+
                         |         |
                      Success    Failure
                         |         |
                         v         v
                   DB ready    DB not ready
                         |         |
                         +----+----+
                              |
                              v
                      /ready reports
                       database state
```

The important change is that the HTTP server can respond even when the database connection has not yet become ready.

This allows Kubernetes to inspect the application's state without treating database unavailability as automatic proof that the HTTP process itself is unhealthy.

## 4. Health and Readiness Endpoints

The backend exposes two distinct endpoints.

### 4.1 `/health` — Application Process Health

The `/health` endpoint checks whether the HTTP application is responding.

Its purpose is to provide a basic indication that the server is alive and able to respond to an HTTP request.

A successful response is:

```text
HTTP 200 OK
```

The endpoint is not intended to prove that MongoDB is available.

This distinction is important because the application process may be healthy even when a database dependency is temporarily unavailable.

### 4.2 `/ready` — Application Readiness

The `/ready` endpoint checks whether the application is ready to serve requests that depend on MongoDB.

Its expected behaviour is:

| Database State | `/ready` Response |
|---|---|
| Connected and ready | HTTP 200 |
| Not connected or not ready | HTTP 503 |

A `503 Service Unavailable` response indicates that the application is not currently ready to receive database-dependent traffic.

When MongoDB becomes available and the application establishes its connection, the endpoint should return `200 OK`.

### 4.3 Why the Endpoints Are Separate

Consider a situation where MongoDB temporarily becomes unavailable.

The HTTP server may still be running and able to respond to requests that do not require the database.

However, requests that require database access may not be served successfully.

If both health and readiness were represented by a single endpoint, Kubernetes could incorrectly treat a database dependency problem as a process failure.

Separating the endpoints allows Kubernetes to make more appropriate decisions:

- `/health` helps establish whether the application process is responding.
- `/ready` establishes whether the application can receive normal database-dependent traffic.

## 5. Kubernetes Health Probes

Kubernetes provides three probe types that help manage application lifecycle behaviour.

### 5.1 Startup Probe

A startup probe gives an application time to initialize before Kubernetes begins enforcing its liveness and readiness checks.

This is particularly useful for applications that may take time to initialize or establish their initial runtime state.

For the Expense Tracker backend, the startup probe uses:

```text
/health
```

on port:

```text
3000
```

The startup probe prevents Kubernetes from treating a slow initial startup as an immediate liveness failure.

### 5.2 Liveness Probe

The liveness probe determines whether the application is still functioning.

For the backend, the configured endpoint is:

```text
/health
```

If the liveness probe repeatedly fails according to the configured thresholds, Kubernetes can restart the affected container.

The liveness check should not depend on MongoDB readiness. Otherwise, a database outage could cause Kubernetes to repeatedly restart a healthy application process.

### 5.3 Readiness Probe

The readiness probe determines whether a pod should receive normal application traffic.

For the backend, the configured endpoint is:

```text
/ready
```

When the database is unavailable, the endpoint returns `503`, and Kubernetes can mark the pod as not ready.

When the database connection becomes available, the endpoint returns `200`, allowing the pod to become ready.

### 5.4 Probe Responsibility Summary

| Probe | Endpoint | Purpose |
|---|---|---|
| Startup | `/health` | Allows time for application startup |
| Liveness | `/health` | Determines whether the application process is responding |
| Readiness | `/ready` | Determines whether the application is ready to receive traffic |

The exact probe timing values, thresholds and configuration should be taken from the active Kubernetes manifest. They are intentionally not reproduced here without verifying the current committed configuration.

## 6. Automated Health Tests

The health redesign was accompanied by automated tests.

The Jenkins execution recorded two test suites:

```text
PASS tests/ready.test.js
PASS tests/health.test.js

Test Suites: 2 passed, 2 total
Tests:       2 passed, 2 total
```

The tests cover the expected behaviour of the two endpoints.

### Readiness Test

The readiness test verifies that the application returns a not-ready response when the database is not ready.

The observed expected response is:

```text
HTTP 503
```

### Health Test

The health test verifies that the HTTP application can respond successfully through its health endpoint.

The observed expected response is:

```text
HTTP 200
```

These tests provide automated evidence that the two endpoints have separate responsibilities.

## 7. Kubernetes Rollout and Troubleshooting

During the backend rollout, we observed startup-probe failures in Kubernetes.

The reported event included:

```text
Startup probe failed:
Get "http://10.244.0.29:3000/health":
dial tcp 10.244.0.29:3000:
connect: connection refused
```

Kubernetes subsequently reported:

```text
Container backend failed startup probe, will be restarted
```

This indicated that Kubernetes could not establish a connection to the backend health endpoint at the time of the probe.

The observation is important because a connection-refused error is different from an HTTP `503` response.

- Connection refused: the server was not accepting the connection at the target address and port.
- HTTP 503: the server responded, but the application reported that it was not ready.

The rollout also showed container restarts before the backend replicas eventually started successfully.

We did not establish a conclusive root cause for the initial startup delay. Therefore, the event is recorded as an observed startup issue rather than attributed to an unverified application-code defect.

### 7.1 Successful Startup Evidence

Subsequent backend logs showed:

```text
Server is listening on port 3000
MongoDB Connected to mongodb
Database connection established successfully.
```

This confirmed that the HTTP server had started and the MongoDB connection had subsequently been established.

### 7.2 Successful Endpoint Verification

The backend health and readiness endpoints were subsequently observed returning successful responses:

```text
/health  -> HTTP 200
/ready   -> HTTP 200
```

This demonstrated that the backend was responding and had become ready after establishing its database connection.

### 7.3 Replica Verification

The backend Deployment was observed with:

```text
NAME      READY   UP-TO-DATE   AVAILABLE
backend   2/2     2            2
```

Both backend replicas eventually reached the expected ready state.

The pod observations also included container restarts during the earlier rollout. Those restart counts are retained as operational evidence rather than hidden by reporting only the final successful state.

## 8. Engineering Lessons

### 8.1 Process Health and Dependency Readiness Are Different

A running HTTP server does not necessarily mean that every application dependency is available.

Health and readiness should represent different operational conditions.

### 8.2 Readiness Controls Traffic

A pod that is running but not ready should not receive normal service traffic.

Kubernetes readiness probes help enforce this distinction.

### 8.3 Liveness Should Avoid Dependency-Induced Restart Loops

A temporary database outage should not automatically cause Kubernetes to restart an otherwise healthy backend process.

Liveness should measure whether the application itself is functioning, while readiness should account for whether it can serve its intended workload.

### 8.4 Startup Probes Protect Slow Initialization

Applications need sufficient time to initialize.

A startup probe helps prevent Kubernetes from applying liveness failure behaviour before the application has had a reasonable opportunity to start.

### 8.5 Logs, Events and Endpoints Provide Different Evidence

A Kubernetes event can show why a probe failed.

Application logs can show what the process was doing.

Health endpoints can show whether the server is responding and whether the application is ready.

Combining these sources gives a better understanding of an operational issue than relying on a single status command.

## 9. Verification Checklist

### Application

- [ ] HTTP server starts independently of database readiness.
- [ ] Backend listens on the expected port.
- [ ] `/health` responds successfully when the HTTP server is running.
- [ ] `/ready` returns `503` when the database is not ready.
- [ ] `/ready` returns `200` after the database connection is established.

### Automated Tests

- [ ] `tests/health.test.js` passes.
- [ ] `tests/ready.test.js` passes.
- [ ] Jenkins records successful test execution.

### Kubernetes

- [ ] Startup probe targets the intended health endpoint.
- [ ] Liveness probe targets the intended health endpoint.
- [ ] Readiness probe targets the readiness endpoint.
- [ ] Backend pods become Ready.
- [ ] Backend Deployment reaches the intended replica count.
- [ ] Unexpected restarts and probe failures are investigated.

### Operational Evidence

- [ ] Backend logs confirm HTTP server startup.
- [ ] Database connection is confirmed.
- [ ] Health and readiness responses are verified.
- [ ] Kubernetes events are inspected when probes fail.

## 10. Conclusion

The backend startup redesign improved the separation between application process health and database readiness.

By allowing the HTTP server to start independently of MongoDB connectivity, the application can expose its operational state more clearly.

Kubernetes can then use startup, liveness and readiness probes for their intended purposes.

The practical rollout also demonstrated why health-check design must be accompanied by proper troubleshooting. Probe failures, container restarts, application logs and endpoint responses must all be considered when evaluating the health of a deployment.

This work provides an important foundation for the final production-like pipeline because a release is not complete simply because its containers have been built and deployed. The application must also start correctly, establish its dependencies and demonstrate that it is ready to serve traffic.