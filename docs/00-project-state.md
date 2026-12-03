# Expense Tracker DevOps — Project State

**Last reviewed:** 3 December 2026  
**Documentation status:** Nine-volume mentorship handbook completed  
**Current activity:** Portfolio-readiness review and documentation alignment

## Project purpose

This repository combines a full-stack Expense Tracker application with an integrated DevOps engineering implementation. It demonstrates how application source moves through containerization, automated CI, artifact publishing, infrastructure provisioning, Kubernetes orchestration, GitOps-based continuous delivery and observability.

It serves as:
- An application delivery project.
- A DevOps engineering portfolio.
- A technical engineering handbook and troubleshooting record.
- Evidence of implementation decisions, experiments and verification.

## Application and platform components

| Concern | Repository implementation |
|---|---|
| Frontend | React application served with Nginx |
| Backend | Node.js / Express |
| Database | MongoDB |
| Containerization | Docker and Docker Compose |
| CI | Jenkins pipelines |
| Artifact distribution | Docker Hub and Amazon ECR workflows |
| Infrastructure as Code | Terraform labs and AWS modules |
| Orchestration | Kubernetes manifests and Kustomize |
| GitOps | Argo CD lab workflow |
| Monitoring | Prometheus, Grafana, Node Exporter configuration |
| Automation | Bash and Python scripts |

## Repository areas

- `app/` — frontend and backend source.
- `docker/` — application Dockerfiles.
- Root Compose files and `deploy/` — multi-container and deployment workflows.
- `terraform/` — local and AWS Terraform labs, environments and reusable modules.
- `kubernetes/` — application manifests and Kustomize configuration.
- `helm/` — Helm chart work.
- `monitoring/` — Prometheus, alert rules and monitoring Compose configuration.
- `scripts/` — deployment, stack startup and Kustomize image update helpers.
- `docs/` — nine-volume handbook and project references.

## Delivery workflow documented by the capstone

```text
GitHub release tag
       |
       v
Jenkins: validate and test
       |
       v
Build frontend and backend images
       |
       v
Publish versioned images to Amazon ECR
       |
       v
Update Kustomize image versions in Git
       |
       v
Argo CD reconciles desired state
       |
       v
Kubernetes / Minikube lab
```

The workflow above describes the capstone architecture and recorded release exercise. A successful image build or push alone is not proof of a healthy deployment; deployment reconciliation and runtime checks are separate verification steps.

## Environment and operational boundaries

The implementation spans local Linux virtual-machine, Docker and Minikube validation environments, alongside AWS infrastructure work. Environment details evolved as the platform developed; older chapter notes may describe the environment and configuration at the time of that implementation stage.

Kubernetes and Argo CD delivery workflows were implemented and validated in a local Minikube environment. They demonstrate production-oriented orchestration and GitOps practices, but should not be represented as a managed production Kubernetes service or proof of a highly available production deployment.

Runtime health is time-dependent. Pod status, image tags, cluster state, monitoring targets and cloud resources must be checked in the relevant environment before making a current operational claim.

## Terraform and cloud notes

The repository contains Terraform labs for local resources and AWS infrastructure. The AWS lab includes reusable modules for networking, security, compute, storage and ECR, plus a development environment configuration. These files demonstrate infrastructure-as-code implementation; their presence does not prove that resources are currently provisioned or remain active.

Review the relevant Terraform plan and state in the intended environment before applying changes. Keep state, credentials and populated variable files private. Do not commit secrets or local Terraform state.

## Completed documentation volumes

1. Docker Fundamentals
2. Jenkins and Continuous Integration
3. Artifact Management and Versioning
4. Infrastructure as Code
5. Frontend and Full-Stack Integration
6. Kubernetes and Container Orchestration
7. Monitoring and Observability
8. GitOps
9. Production-Like DevOps Pipeline

See [the handbook index](README.md) and [the 12-phase roadmap](DEVOPS-ROADMAP.md).

## Current portfolio-readiness work

- Refresh top-level and component README files.
- Replace obsolete "planned" and "upcoming" descriptions with accurate implementation summaries.
- Check internal links and directory references.
- Review Compose, Terraform, Kubernetes, Jenkins and monitoring documentation against actual files.
- Identify operational or configuration issues separately from documentation changes.
- Keep claims evidence-based and make lab/production boundaries explicit.

## Working principles

- Understand before automating.
- Verify before assuming.
- Use controlled failure experiments to understand system behaviour.
- Prefer evidence from commands, tests, logs, manifests and runtime state.
- Document the reasoning and trade-offs, not just the final command.
