<img width="1200" height="675" alt="4532f1ad-13c2-42fd-be7a-206ac63ea82c" src="https://github.com/user-attachments/assets/9ace8f2e-044a-4bd8-84a5-e844b1987d17" /># Expense Tracker — DevOps Engineering Portfolio
![Uploading 4532f<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="675" viewBox="0 0 1200 675" font-family="Segoe UI, Helvetica, Arial, sans-serif">
  <rect width="1200" height="675" fill="#0f172a"/>
  <text x="600" y="58" text-anchor="middle" font-size="34" font-weight="700" fill="#f8fafc">Expense Tracker — DevOps Delivery Pipeline</text>
  <text x="600" y="90" text-anchor="middle" font-size="17" fill="#94a3b8">Jenkins CI · Amazon ECR · Terraform on AWS · Kubernetes · Argo CD GitOps · Prometheus &amp; Grafana</text>

  <defs>
    <marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">
      <path d="M0,0 L8,3 L0,6 Z" fill="#38bdf8"/>
    </marker>
  </defs>

  <!-- Row 1: delivery flow -->
  <g font-size="18" font-weight="600" text-anchor="middle">
    <rect x="40" y="140" width="170" height="86" rx="14" fill="#1e293b" stroke="#38bdf8" stroke-width="2"/>
    <text x="125" y="176" fill="#f8fafc">GitHub</text>
    <text x="125" y="202" font-size="14" font-weight="400" fill="#94a3b8">source + release tag</text>

    <rect x="275" y="140" width="190" height="86" rx="14" fill="#1e293b" stroke="#f59e0b" stroke-width="2"/>
    <text x="370" y="176" fill="#f8fafc">Jenkins CI</text>
    <text x="370" y="202" font-size="14" font-weight="400" fill="#94a3b8">test · build · tag</text>

    <rect x="530" y="140" width="190" height="86" rx="14" fill="#1e293b" stroke="#fb923c" stroke-width="2"/>
    <text x="625" y="176" fill="#f8fafc">Amazon ECR</text>
    <text x="625" y="202" font-size="14" font-weight="400" fill="#94a3b8">version + SHA images</text>

    <rect x="785" y="140" width="170" height="86" rx="14" fill="#1e293b" stroke="#a78bfa" stroke-width="2"/>
    <text x="870" y="176" fill="#f8fafc">Kustomize</text>
    <text x="870" y="202" font-size="14" font-weight="400" fill="#94a3b8">GitOps config commit</text>

    <rect x="1015" y="140" width="150" height="86" rx="14" fill="#1e293b" stroke="#34d399" stroke-width="2"/>
    <text x="1090" y="176" fill="#f8fafc">Argo CD</text>
    <text x="1090" y="202" font-size="14" font-weight="400" fill="#94a3b8">sync + self-heal</text>
  </g>
  <g stroke="#38bdf8" stroke-width="3">
    <line x1="212" y1="183" x2="268" y2="183" marker-end="url(#arrow)"/>
    <line x1="467" y1="183" x2="523" y2="183" marker-end="url(#arrow)"/>
    <line x1="722" y1="183" x2="778" y2="183" marker-end="url(#arrow)"/>
    <line x1="957" y1="183" x2="1008" y2="183" marker-end="url(#arrow)"/>
  </g>

  <!-- Kubernetes box -->
  <rect x="300" y="290" width="700" height="230" rx="18" fill="#111c33" stroke="#326ce5" stroke-width="2.5" stroke-dasharray="8 6"/>
  <text x="650" y="328" text-anchor="middle" font-size="21" font-weight="700" fill="#93c5fd">Kubernetes (Minikube lab) · Helm + Kustomize</text>
  <g font-size="17" font-weight="600" text-anchor="middle">
    <rect x="340" y="360" width="190" height="110" rx="12" fill="#1e293b" stroke="#38bdf8"/>
    <text x="435" y="402" fill="#f8fafc">Frontend</text>
    <text x="435" y="428" font-size="14" font-weight="400" fill="#94a3b8">React + Nginx</text>
    <text x="435" y="450" font-size="14" font-weight="400" fill="#94a3b8">Ingress · 2 replicas</text>

    <rect x="565" y="360" width="190" height="110" rx="12" fill="#1e293b" stroke="#34d399"/>
    <text x="660" y="402" fill="#f8fafc">Backend</text>
    <text x="660" y="428" font-size="14" font-weight="400" fill="#94a3b8">Node.js / Express</text>
    <text x="660" y="450" font-size="14" font-weight="400" fill="#94a3b8">probes · /health /ready</text>

    <rect x="790" y="360" width="180" height="110" rx="12" fill="#1e293b" stroke="#4ade80"/>
    <text x="880" y="402" fill="#f8fafc">MongoDB</text>
    <text x="880" y="428" font-size="14" font-weight="400" fill="#94a3b8">persistent volume</text>
    <text x="880" y="450" font-size="14" font-weight="400" fill="#94a3b8">ConfigMap + Secret</text>
  </g>
  <g stroke="#38bdf8" stroke-width="2.5">
    <line x1="532" y1="415" x2="558" y2="415" marker-end="url(#arrow)"/>
    <line x1="757" y1="415" x2="783" y2="415" marker-end="url(#arrow)"/>
    <path d="M1090,228 L1090,262 L900,262" fill="none" marker-end="url(#arrow)"/>
  </g>

  <!-- Side boxes -->
  <g font-size="17" font-weight="600" text-anchor="middle">
    <rect x="40" y="330" width="210" height="150" rx="14" fill="#1e293b" stroke="#a78bfa" stroke-width="2"/>
    <text x="145" y="372" fill="#f8fafc">Terraform · AWS</text>
    <text x="145" y="400" font-size="14" font-weight="400" fill="#94a3b8">VPC · EC2 · IAM</text>
    <text x="145" y="424" font-size="14" font-weight="400" fill="#94a3b8">ECR · S3 remote state</text>
    <text x="145" y="448" font-size="14" font-weight="400" fill="#94a3b8">reusable modules</text>

    <rect x="40" y="520" width="1120" height="105" rx="14" fill="#1e293b" stroke="#f472b6" stroke-width="2"/>
    <text x="600" y="562" fill="#f8fafc">Observability — Prometheus · Node Exporter · Grafana</text>
    <text x="600" y="592" font-size="15" font-weight="400" fill="#94a3b8">application metrics · alert rules with tests · health and readiness checks · troubleshooting from logs and events</text>
  </g>
  <line x1="252" y1="405" x2="293" y2="405" stroke="#a78bfa" stroke-width="2.5" marker-end="url(#arrow)"/>

  <text x="600" y="658" text-anchor="middle" font-size="14" fill="#64748b">Production-style delivery workflow validated in lab environments — see README for the operational boundary.</text>
</svg>
1ad-13c2-42fd-be7a-206ac63ea82c.svg…]()

An end-to-end DevOps engineering project demonstrating the design and implementation of a production-style software delivery pipeline around a full-stack Expense Tracker application. It integrates application containerization, automated CI, artifact management, Infrastructure as Code, Kubernetes orchestration, GitOps-based continuous delivery and observability into a traceable release workflow.

The repository preserves the architecture decisions, implementation details, controlled failure investigations, troubleshooting records and verification evidence behind that engineering work.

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

**Environment and operational boundary:** The delivery workflow follows production-oriented engineering practices. Kubernetes and Argo CD deployment validation was performed in a local Minikube environment, alongside AWS/Terraform and ECR implementation work. This demonstrates a production-style pipeline; it does not claim that the application is currently operating as a highly available, fully hardened production service.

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

The nine-volume engineering implementation and its supporting handbook are complete. The current stage is a portfolio-readiness review: refreshing navigation, checking that documentation matches the implementation, validating commands and configuration, and making evidence easy for reviewers to follow.

## Production-readiness boundary

This repository demonstrates an integrated, production-style DevOps delivery workflow validated across local, cloud and Kubernetes lab environments. It does not, by itself, establish that a production service is currently running or fully hardened. A real production deployment would require environment-specific validation of security controls, secrets management, dependency remediation, high availability, backups and recovery, access policies, resource sizing, alert delivery and operational ownership.

---

**Repository:** [Medonati/expense-tracker-devops](https://github.com/Medonati/expense-tracker-devops)
