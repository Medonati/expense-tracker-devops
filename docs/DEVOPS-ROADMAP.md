# DevOps Engineering Roadmap

## Expense Tracker DevOps Project

This is the source-of-truth roadmap for the Expense Tracker DevOps engineering implementation. It defines twelve phases, progressing from application foundation through infrastructure automation, continuous delivery, Kubernetes, observability, GitOps and an integrated production-style delivery pipeline.

The roadmap phases are not numbered one-to-one with the nine documentation volumes. Each volume records a substantial body of work and may cover more than one phase.

## Roadmap at a glance

| Phase | Focus | Status |
|---|---|---|
| 1 | Application Foundation | Completed |
| 2 | Containerization | Completed |
| 3 | CI / Jenkins | Completed |
| 4 | Artifact Management | Completed |
| 5 | Infrastructure as Code | Completed |
| 6 | Cloud Infrastructure | Completed |
| 7 | Continuous Delivery | Completed |
| 8 | Application Integration | Completed |
| 9 | Kubernetes | Completed |
| 10 | Monitoring & Observability | Completed |
| 11 | GitOps | Completed |
| 12 | Production-Like DevOps Pipeline | Completed |

## Phase 1 — Application Foundation

**Objective:** Understand the application before automating its build and delivery.

**Focus:** application structure, Node.js runtime, Express API, frontend, MongoDB integration, environment configuration, startup behaviour, health and readiness endpoints.

**Evidence:** application source under `app/` and foundational application documentation across the handbook.

## Phase 2 — Containerization

**Objective:** Package the application consistently and understand the runtime boundaries of containers.

**Focus:** Dockerfiles, images and layers, build context, .dockerignore, networking, service discovery, volumes, health checks, multi-stage frontend builds and Docker Compose.

**Documentation:** [Volume 1 — Docker](Volume-1-Docker/README.md).

## Phase 3 — CI / Jenkins

**Objective:** Automate repeatable source validation, testing and artifact creation.

**Focus:** Jenkins architecture, Pipeline as Code, Jenkins tools, SCM integration, dependency installation, validation, automated tests, Docker integration, credentials and pipeline troubleshooting.

**Documentation:** [Volume 2 — Jenkins](Volume-2-Jenkins/README.md).

## Phase 4 — Artifact Management

**Objective:** Treat container images as identifiable, traceable and controlled release artifacts.

**Focus:** image optimization, vulnerability scanning and remediation exercises, tags, digests, OCI metadata, provenance, registry publishing, distribution and lifecycle cleanup.

**Documentation:** [Volume 3 — Artifact Management](Volume-3-Artifact-Management/README.md).

## Phase 5 — Infrastructure as Code

**Objective:** Define infrastructure declaratively and understand Terraform's lifecycle and state model.

**Focus:** providers, resources, variables, outputs, data sources, dependencies, modules, validation, planning, state, remote state, locking, workspaces and Terraform workflows.

**Documentation:** [Volume 4 — Infrastructure as Code](Volume-4-Infrastructure-as-Code/README.md).

## Phase 6 — Cloud Infrastructure

**Objective:** Apply infrastructure-as-code concepts to AWS resources and understand their operational and cost implications.

**Focus:** IAM roles and policies, VPC networking, subnets, route tables, internet gateway, security groups, EC2, S3, ECR, remote Terraform state, runtime configuration and cloud troubleshooting.

AWS Free Tier and cost awareness remain constraints for future experimentation. Repository definitions do not prove that resources are currently provisioned or active.

**Documentation:** [Volume 4 — Infrastructure as Code](Volume-4-Infrastructure-as-Code/README.md).

## Phase 7 — Continuous Delivery

**Objective:** Move beyond producing artifacts and introduce controlled deployment, runtime configuration and verification.

**Focus:** release and deployment workflows, image distribution, environment configuration, deployment automation, health checks, readiness, rollout verification and recovery.

**Documentation:** [Volume 4](Volume-4-Infrastructure-as-Code/README.md), [Volume 5](Volume-5-Frontend-and-Full-Stack-Integration/README.md) and [Volume 9](Volume-9-Production-Like-DevOps-Pipeline/README.md).

## Phase 8 — Application Integration

**Objective:** Integrate the frontend and backend into a complete deployable application.

**Focus:** React build process, Nginx, reverse proxying, frontend/backend communication, API routing, separate application images, ECR distribution, Docker Compose and end-to-end application verification.

**Documentation:** [Volume 5 — Frontend and Full-Stack Integration](Volume-5-Frontend-and-Full-Stack-Integration/README.md).

## Phase 9 — Kubernetes

**Objective:** Orchestrate the application workloads and understand desired state, controllers and runtime behaviour.

**Focus:** Pods, Deployments, ReplicaSets, Services, DNS, ConfigMaps, Secrets, persistent storage, Ingress, scaling, rolling updates, resource requests and limits, probes and troubleshooting.

**Documentation:** [Volume 6 — Kubernetes](Volume-6-Kubernetes-and-Container-Orchestration/README.md).

## Phase 10 — Monitoring & Observability

**Objective:** Observe application and infrastructure behaviour and use evidence to investigate operational problems.

**Focus:** logs, metrics, health, Prometheus, Grafana, Node Exporter, application metrics, scrape targets, alert rules, dashboards and incident investigation.

**Documentation:** [Volume 7 — Monitoring & Observability](Volume-7-Monitoring-and-Observability/README.md).

## Phase 11 — GitOps

**Objective:** Manage Kubernetes deployment configuration declaratively through Git and a reconciliation controller.

**Focus:** desired state, Argo CD, automated synchronization, reconciliation, drift detection, recovery, access control, RBAC, AppProjects and operational security.

**Documentation:** [Volume 8 — GitOps](Volume-8-GitOps/README.md).

## Phase 12 — Production-Like DevOps Pipeline

**Objective:** Integrate the preceding practices into a traceable release and deployment workflow.

**Focus:** release tags, exact source revisions, Jenkins validation and tests, frontend/backend image builds, ECR publishing, artifact digests, GitOps handoff, Argo CD reconciliation, Kubernetes rollout verification, health, monitoring and failure recovery.

**Documentation:** [Volume 9 — Production-Like DevOps Pipeline](Volume-9-Production-Like-DevOps-Pipeline/README.md).

## Completion status

All twelve phases have been implemented and documented across the nine volumes. This records completion of the planned engineering scope and production-style delivery workflow; it does not claim that a production service is currently running or that every production-hardening control is implemented.

The current repository activity is portfolio readiness: checking documentation against implementation, validating links and commands, clarifying environment boundaries, and identifying technical issues that should be addressed separately.

## Milestone workflow

```text
Understand the problem
        |
        v
Study architecture and trade-offs
        |
        v
Implement collaboratively
        |
        v
Test and experiment
        |
        v
Verify with evidence
        |
        v
Document findings
        |
        v
Commit and push
        |
        v
Tag completed volumes
```

The engineering principles remain: understand before automating, verify before assuming, and document what was actually observed.
