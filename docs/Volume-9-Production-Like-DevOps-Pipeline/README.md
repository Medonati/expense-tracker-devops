# Volume 9 — Production-Like DevOps Pipeline

## Overview

This is the capstone implementation of the Expense Tracker DevOps platform. It integrates source control, Jenkins validation and tests, container image publishing, GitOps configuration updates, Argo CD reconciliation, Kubernetes workloads and observability into one traceable release workflow.

The implementation demonstrates a production-style delivery pipeline, with Kubernetes deployment validation performed in a local Minikube environment and Amazon ECR used for container image distribution. It applies production-oriented engineering practices without claiming that the application is currently operating as a fully hardened production service.

## Production-Style Release Workflow

```text
GitHub release tag
       |
       v
Jenkins Multibranch Pipeline
       |
       +--> Checkout tagged source revision
       +--> Install dependencies
       +--> Validate source
       +--> Run automated tests
       +--> Build frontend and backend images
       |
       v
Amazon ECR
       |
       v
Jenkins updates Kustomize image references
       |
       v
GitOps configuration commit in Git
       |
       v
Argo CD reconciliation
       |
       v
Kubernetes / Minikube
       |
       +--> Frontend
       +--> Backend
       +--> MongoDB
       |
       v
Rollout, health and application verification
       |
       v
Prometheus / Grafana / logs / alerts
```

A release is not complete merely because Jenkins succeeds or an image is pushed. The deployment must also be reconciled and independently verified in the target runtime.

## Responsibilities and boundaries

| Component | Responsibility |
|---|---|
| GitHub | Source code, release tags and desired deployment configuration |
| Jenkins | Source validation, tests, image build/publish and GitOps handoff |
| Amazon ECR | Stores versioned frontend and backend images |
| Kustomize | Composes Kubernetes resources and specifies image versions |
| Argo CD | Watches Git deployment configuration and reconciles desired state |
| Kubernetes / Minikube | Runs application workloads and services |
| Prometheus | Collects metrics |
| Grafana | Visualizes monitoring data |

Terraform and infrastructure provisioning remain separately controlled; an application release does not automatically run Terraform.

## Recorded release evidence

The December 2, 2026 Jenkins evidence for release `v1.0.8` records source commit `ea67c899cc2813d7100eae167a72e4ded96a17bb`.

The run recorded:
- Backend `npm ci` completed.
- `npm run validate` completed using `node --check app.js`.
- `npm test` passed the `ready.test.js` and `health.test.js` suites (2 tests total).
- Frontend and backend images were built and pushed to ECR with `1.0.8` and `ea67c89` tags.
- The GitOps update created commit `df63879`, message: `chore(gitops): deploy Expense Tracker 1.0.8`.

Recorded image digests:

**Backend**
```text
sha256:c6df5e714319e8affc8d7f9c706c86ec31cf213cb5335bf36dc3ab9fa524f371
```

**Frontend**
```text
sha256:31c7e19fed5b8f95a218a709158d255c5c75bfed67624cde853990a65c791fa7
```

Separate Kubernetes observations showed startup-probe connection-refused events and container restarts before the backend replicas eventually started, connected to MongoDB and returned successful `/health` and `/ready` responses. The recorded final backend replica count was 2/2. The precise cause of the initial startup delay was not conclusively established.

The Jenkins log also reported npm dependency audit findings. A successful pipeline does not mean those findings were remediated. Security scanning and dependency remediation should be described only to the extent supported by the actual pipeline and follow-up evidence.

## Health and deployment verification

The backend exposes:
- `/health` for HTTP process/server health.
- `/ready` for readiness to serve database-dependent requests.

Kubernetes startup, liveness and readiness probes have distinct responsibilities. The relevant implementation and tests are described in [02 — Application Startup and Health Lifecycle](02-Application-Startup-and-Health-Lifecycle.md).

The capstone reinforces that synchronization status, workload health and application availability are separate checks. Each must be verified independently.

## Documentation map

The files present in this volume are:

| File | Scope |
|---|---|
| [01 — Production Architecture and Delivery Flow](01-Production-Architecture-and-Delivery-Flow.md) | Integrated architecture and release sequence |
| [02 — Application Startup and Health Lifecycle](02-Application-Startup-and-Health-Lifecycle.md) | Startup, health/readiness endpoints and probes |
| [03 — Release Management and Versioning](03-Release-Management-and-Versioning.md) | Release tags and artifact identity |
| [04 — Jenkins CI Pipeline](04-Jenkins-CI-Pipeline.md) | Pipeline stages and execution |
| [05 — Artifact Publishing and Registry Management](05-Artifact%20Publishing%20and%20Registry%20Management.md) | Image publishing and registry workflow |
| [06 — GitOps Deployment Handoff](06-GitOps-Deployment-Handoff.md) | Git-based deployment configuration update |
| [07 — Production Deployment Verification](07-Production-Deployment-Verification.md) | Deployment and runtime verification |
| [08 — Monitoring and Observability](08-Monitoring-and-Observability.md) | Metrics and monitoring |
| [09 — Failure Handling and Recovery](09-Failure-Handling-and-Recovery.md) | Failure investigation and recovery |
| [10 — Security and Operational Hardening](10-Security-and-Operational-Hardening.md) | Security and operational considerations |
| [11 — End-to-End Release Validation and Capstone Completion](11-End-to-End%20Release%20Validation%20and%20Capstone%20Completion.md) | Final release evidence and completion |

## Outcome

**Volume 9 — Production-Like DevOps Pipeline: Completed.**

The capstone implements and documents a release path from a tagged source revision through automated validation, testing, traceable image publishing, GitOps configuration handoff, Argo CD reconciliation, Kubernetes rollout verification and observability. The Minikube validation context and outstanding operational hardening requirements remain explicit.

The key principle is that a successful build or image push is not, by itself, a successful application release.
