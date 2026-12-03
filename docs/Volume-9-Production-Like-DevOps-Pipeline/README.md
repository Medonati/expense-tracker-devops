# Volume 9 — Production-Like DevOps Pipeline

## 1. Introduction

This is the final capstone of the Expense Tracker DevOps mentorship. It brings the engineering work from the preceding volumes together into one release and operations workflow.

The objective is to demonstrate how a change to application source code becomes a tested, versioned container release, how that release is published to Amazon Elastic Container Registry (ECR), how deployment configuration is updated through Git, and how Argo CD and Kubernetes deliver and operate the application. The workflow also includes application health, monitoring, verification, failure investigation and recovery.

This volume is an integration project, not a replacement for the earlier volumes. It explains how the previously learned components interact and what operational guarantees each stage does—and does not—provide.

## 2. Capstone Objectives

- Trace a release from a source revision and Git release tag to the deployed application.
- Preserve tag-driven Jenkins Multibranch Pipeline behaviour and build the exact commit referenced by the release tag.
- Validate application source and run automated tests before publishing artifacts.
- Build frontend and backend container images with traceable version and commit identifiers.
- Publish the images to the existing Amazon ECR repositories and record their digests.
- Hand off deployment configuration changes to GitOps without creating a Jenkins release loop.
- Use Argo CD as the deployment reconciler and Kubernetes as the runtime platform.
- Explain the application's startup, health, readiness and liveness design.
- Verify deployment health and application behaviour, and use Prometheus and Grafana for observability.
- Investigate failures and document recovery based on actual evidence.

## 3. End-to-End Release Flow

```text
Developer change
      |
      v
GitHub source repository
      |
      | Push a release tag (vX.Y.Z)
      v
Jenkins Multibranch Pipeline
      |
      +--> Checkout exact tagged commit
      +--> Install dependencies
      +--> Validate source
      +--> Run automated tests
      +--> [Security checks: confirm final configured gates]
      |
      v
Build frontend and backend images
      |
      +--> Version tag
      +--> Git-SHA tag
      +--> Verify image metadata/digests
      |
      v
Amazon ECR
      |
      v
Jenkins updates GitOps deployment configuration
      |
      v
GitHub desired-state commit
      |
      v
Argo CD detects and reconciles the change
      |
      v
Kubernetes / Minikube
      |
      +--> Frontend
      +--> Backend
      +--> MongoDB
      |
      v
Health, rollout and application verification
      |
      v
Prometheus / Grafana / logs / alerts
```

The release tag is the release signal. An ordinary source or documentation push is not intended to trigger a release. The GitOps configuration commit is a deployment event for Argo CD; it must not cause another Jenkins release build.

## 4. System Boundaries and Ownership

| Component | Responsibility | Ownership Boundary |
|---|---|---|
| GitHub | Source code, release tags and desired deployment configuration | Version-controlled source of truth |
| Jenkins | CI orchestration, tests, image build/publish and GitOps handoff | Does not directly own live Kubernetes workload state |
| Amazon ECR | Stores versioned frontend and backend images | Artifact registry |
| Argo CD | Watches Git deployment configuration and reconciles it | Deployment controller |
| Kubernetes / Minikube | Runs the application workloads and services | Runtime orchestration |
| Prometheus | Collects metrics | Monitoring data collection |
| Grafana | Presents dashboards and operational signals | Observability interface |

A single deployment mechanism must own a given set of Kubernetes resources. Kustomize and Helm must not simultaneously manage the same resources. The final documentation will identify the active Argo CD application and the actual deployment path used for the release.

Terraform and infrastructure provisioning remain separately controlled. An application release must not automatically run Terraform as part of its normal delivery path.

## 5. Release Traceability

A release should be traceable through these identifiers:

- Git release tag, for example `v1.0.8`.
- Full and short Git commit SHA.
- Container image version tag, for example `1.0.8`.
- Container image commit-SHA tag.
- Image digest recorded by the registry/build output.
- GitOps commit that updates the deployment image references.
- Argo CD observed revision and Kubernetes rollout state.

The December 2, 2026 Jenkins evidence for `v1.0.8` records source commit `ea67c89` (full SHA `ea67c899cc2813d7100eae167a72e4ded96a17bb`). Jenkins built and pushed frontend and backend images tagged `1.0.8` and `ea67c89`.

The recorded image digests were:

**Backend:**

```text
sha256:c6df5e714319e8affc8d7f9c706c86ec31cf213cb5335bf36dc3ab9fa524f371
```

**Frontend:**

```text
sha256:31c7e19fed5b8f95a218a709158d255c5c75bfed67624cde853990a65c791fa7
```

The same run's GitOps stage created commit `df63879` with message:

```text
chore(gitops): deploy Expense Tracker 1.0.8
```

These identifiers provide a concrete release trace, while final cluster-side verification is recorded separately.

## 6. Application Health Design

Application health is a central part of this capstone. The backend's startup sequence was changed so that the HTTP server can start independently of the MongoDB connection becoming ready. This allows Kubernetes to distinguish a running process from an application that is ready to serve database-dependent traffic.

The intended endpoint responsibilities are:

- `/health`: Process/server health. A successful response indicates that the HTTP server is responding.
- `/ready`: Readiness. A successful response indicates that the application can serve requests that depend on MongoDB; an unavailable database should result in a not-ready response.

Kubernetes probes have distinct purposes:

- **Startup probe:** Gives the application time to start before liveness checks are enforced.
- **Liveness probe:** Detects a process that is no longer healthy and may need restarting.
- **Readiness probe:** Controls whether a pod should receive service traffic.

The detailed health document captures the endpoint implementation, probe configuration, tests and observed rollout evidence. See [02 — Application Startup and Health Lifecycle](02-Application-Startup-and-Health-Lifecycle.md).

## 7. Current Implementation Evidence

The available December 2, 2026 Jenkins run supports the following:

- Jenkins checked out the commit associated with release tag `v1.0.8`.
- `npm ci` completed for the backend.
- `npm run validate` completed successfully using `node --check app.js`.
- `npm test` passed two test suites: `ready.test.js` and `health.test.js` (2 tests total).
- Both frontend and backend images were built and tagged with `1.0.8` and `ea67c89`.
- Both images were pushed to the existing ECR repositories.
- Jenkins updated the Kustomize image references and created GitOps commit `df63879`.

Separate Kubernetes observations during the rollout showed startup-probe connection-refused events and container restarts before both backend replicas eventually logged successful server startup and MongoDB connection, and returned successful `/health` and `/ready` responses.

The observed final deployment count was `2/2` backend replicas. The exact cause of the initial startup delay was not conclusively established, so this documentation does not attribute it to a single root cause.

The v1.0.8 Jenkins log also reported npm dependency audit findings. These findings must not be described as resolved merely because the pipeline passed. The final capstone should state the actual security scanning/gating configuration and the disposition of dependency findings after inspection.

## 8. Documentation Map

| File | Scope |
|---|---|
| `01-Production-Architecture-and-Delivery-Flow.md` | Integrated architecture, release sequence and component boundaries |
| `02-Application-Startup-and-Health-Lifecycle.md` | Database startup redesign, endpoints, probes and tests |
| `03-Release-Management-and-Versioning.md` | Release tags, exact source revisions, image tags and digests |
| `04-Jenkins-CI-Pipeline.md` | Multibranch configuration, stages, quality gates and execution |
| `05-Container-Build-and-ECR-Publishing.md` | Image construction, metadata, tagging and registry publishing |
| `06-Automated-GitOps-Handoff.md` | Deployment configuration update and Git commit behaviour |
| `07-ArgoCD-Continuous-Delivery.md` | Application source, sync, reconciliation and rollout verification |
| `08-Kubernetes-Application-Operations.md` | Workloads, services, probes, scaling and runtime troubleshooting |
| `09-Monitoring-and-Observability.md` | Prometheus, Grafana, metrics, alerts and logs |
| `10-Failure-Handling-and-Recovery.md` | Failure modes, diagnosis, safe recovery and lessons |
| `11-End-to-End-Release-Validation.md` | Final release exercise, evidence and completion criteria |

## 9. Completion Criteria

Volume 9 is complete when a release tag can be followed through the entire path—from the exact source commit, through validation and tests, traceable image publication, GitOps configuration update, Argo CD reconciliation, Kubernetes rollout, and application/monitoring verification.

Failure handling and recovery must also be documented from observed exercises.

The final README and architecture diagram will describe only functionality that has been implemented and verified. Intended or planned controls will be labelled as such rather than presented as completed production capabilities.

## 10. Engineering Principle

A successful Jenkins build or image push is not, by itself, a successful application release.

A release is complete only after the intended deployment has reconciled, the workloads are healthy, the application is available, and the deployed version can be traced back to its source revision and artifacts.