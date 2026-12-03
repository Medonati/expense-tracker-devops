# Expense Tracker — DevOps Engineering Portfolio

An end-to-end DevOps engineering project built around a full-stack Expense Tracker application. This repository demonstrates the engineering practices used to build, package, validate, release, deploy and observe an application across local, cloud and Kubernetes lab environments.

The work is documented as a practical engineering journey: implementation, architecture decisions, controlled experiments, troubleshooting, verification evidence and lessons learned.

## Project overview

| Layer | Technologies and practices |
|---|---|
| Frontend | React, Nginx |
| Backend | Node.js, Express |
| Data store | MongoDB |
| Containerization | Docker, Docker Compose |
| CI/CD | Jenkins Pipeline as Code |
| Artifact registry | Amazon Elastic Container Registry (ECR) |
| Infrastructure as Code | Terraform |
| Orchestration | Kubernetes, Kustomize |
| GitOps | Argo CD |
| Monitoring | Prometheus, Grafana, Node Exporter |
| Automation | Bash and Python |

## Architecture and delivery workflow

The capstone connects source control, CI, artifact publishing and GitOps-based deployment:

```text
Developer
   |
   v
GitHub source repository
   |
   | Release tag
   v
Jenkins pipeline
   |
   +--> Install dependencies
   +--> Validate source
   +--> Run automated tests
   +--> Build frontend and backend images
   |
   v
Amazon ECR
   |
   | Version + Git SHA image tags
   v
Kustomize image update
   |
   v
GitOps configuration commit
   |
   v
Argo CD
   |
   | Reconciliation
   v
Kubernetes (Minikube lab)
   |
   +--> Frontend
   +--> Backend
   +--> MongoDB

Observability configuration:
Prometheus + Node Exporter + Grafana
```

**Important environment distinction:** Kubernetes and Argo CD deployment exercises are performed in a local Minikube lab. The project also contains AWS/Terraform and ECR work. This is a portfolio and learning environment, not a claim that the application is a highly available, hardened production service.

## What this project demonstrates

### Application and containers
- A full-stack application with separate frontend and backend components and a MongoDB data store.
- Dockerfiles for application container images.
- Docker Compose configurations for multi-service workflows.
- Container networking, runtime configuration, health checks and persistent storage concepts.

### Continuous integration and release automation
- Jenkins pipelines maintained as code.
- Dependency installation, source validation and automated backend tests.
- Tag-driven release stages.
- Frontend and backend image builds.
- Version and Git-SHA image tags to support traceability.

### Artifact management
- Publishing application images to Amazon ECR.
- Distinguishing image tags from immutable image digests.
- Recording source revision and artifact identity as part of release evidence.
- Documentation covering image optimization, security, vulnerability remediation and lifecycle management.

### Infrastructure as Code and cloud
- Terraform fundamentals, state management, reusable modules and AWS labs.
- Infrastructure examples covering networking, IAM, security groups, compute and ECR.
- A separation between infrastructure provisioning and application delivery workflows.

### Kubernetes and GitOps
- Kubernetes Deployments and Services for the application components.
- ConfigMaps and Secret references for runtime configuration.
- Persistent storage configuration for MongoDB.
- Frontend Ingress configuration.
- Kustomize-based resource composition and image updates.
- Argo CD synchronization, reconciliation, drift detection and recovery exercises.

### Monitoring and observability
- Prometheus scrape configuration and alert rules.
- Node Exporter configuration.
- Grafana service configuration.
- Application metrics instrumentation and monitoring documentation.

## Repository map

| Directory / file | What you'll find |
|---|---|
| `app/` | Frontend and backend application source |
| `docker/` | Application Dockerfiles |
| `deploy/` | Deployment-related Compose configuration |
| `compose.dev.yml`, `compose.full.yml`, `docker-compose.yml` | Root-level Compose workflows |
| `terraform/` | Terraform environments, modules and labs |
| `kubernetes/` | Kubernetes manifests and Kustomize configuration |
| `helm/` | Helm chart work |
| `monitoring/` | Prometheus, alert rules and monitoring Compose configuration |
| `scripts/` | Deployment and Kustomize image-update scripts |
| `Jenkinsfile` | Jenkins pipeline for Docker Hub image publishing |
| `Jenkinsfile.ecr` | Jenkins pipeline for ECR publishing and GitOps handoff |
| `docs/` | Nine-volume DevOps handbook, architecture notes and lab evidence |

## Documentation

The documentation is organized into nine volumes. Start with the [documentation index](docs/README.md), or explore a specific area:

1. [Docker Fundamentals](docs/Volume-1-Docker/README.md)
2. [Jenkins and Continuous Integration](docs/Volume-2-Jenkins/README.md)
3. [Artifact Management and Versioning](docs/Volume-3-Artifact-Management/README.md)
4. [Infrastructure as Code with Terraform](docs/Volume-4-Infrastructure-as-Code/README.md)
5. [Frontend and Full-Stack Integration](docs/Volume-5-Frontend-and-Full-Stack-Integration/README.md)
6. [Kubernetes and Container Orchestration](docs/Volume-6-Kubernetes-and-Container-Orchestration/README.md)
7. [Monitoring and Observability](docs/Volume-7-Monitoring-and-Observability/)
8. [GitOps with Argo CD](docs/Volume-8-GitOps/README.md)
9. [Production-Like DevOps Pipeline](docs/Volume-9-Production-Like-DevOps-Pipeline/README.md)

Additional project references:
- [DevOps roadmap](docs/DEVOPS-ROADMAP.md)
- [Project state](docs/00-project-state.md)
- [Mentorship handoff and working principles](docs/MENTOR-HANDOFF.md)
- [Lab architecture](docs/lab-architecture.md)

## Engineering principles

- **Understand before automating:** establish the problem and architecture before introducing tooling.
- **Verify with evidence:** use pipeline output, test results, manifests, logs, events and runtime state.
- **Separate responsibilities:** CI validates and publishes artifacts; GitOps reconciles deployment configuration.
- **Preserve traceability:** connect source revisions, release tags, image identifiers and deployment commits.
- **Learn from failure:** use controlled experiments and troubleshooting to understand system behaviour.
- **Document the reasoning:** explain not only what changed, but why it changed and how it was verified.

## Current portfolio focus

The nine-volume mentorship documentation is complete. The next stage is a portfolio-readiness review: refreshing navigation, checking that documentation matches the implementation, validating commands and configuration, and making evidence easy for reviewers to follow.

## Production-readiness boundary

This repository demonstrates practical DevOps workflows in learning and lab environments. It does not, by itself, establish production readiness. A real production deployment would require environment-specific validation of security controls, secrets management, dependency remediation, high availability, backups and recovery, access policies, resource sizing, alert delivery and operational ownership.

---

**Repository:** [Medonati/expense-tracker-devops](https://github.com/Medonati/expense-tracker-devops)
