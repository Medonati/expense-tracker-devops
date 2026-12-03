# 01 — Production Architecture and Delivery Flow

## 1. Introduction

The purpose of this document is to describe the integrated architecture of the Expense Tracker DevOps project and explain how the different tools and processes work together to deliver and operate the application.

Throughout the mentorship, the application evolved from a locally developed Node.js and MongoDB application into a containerized, automated and Kubernetes-managed application.

The final architecture connects:

- GitHub for source control and version management.
- Jenkins for Continuous Integration and artifact delivery.
- Docker for application containerization.
- Amazon ECR for container image storage.
- GitOps for declarative deployment configuration.
- Argo CD for continuous delivery and reconciliation.
- Kubernetes for application orchestration.
- Prometheus and Grafana for monitoring and observability.

The architecture is designed around a clear separation of responsibilities. Jenkins builds and publishes application artifacts, while Argo CD reconciles the deployment configuration stored in Git with the Kubernetes environment.

## 2. High-Level Architecture

```text
                         DEVELOPER
                             |
                             |
                      Application Change
                             |
                             v
                    GITHUB SOURCE REPOSITORY
                             |
                       Release Tag
                         (v1.0.8)
                             |
                             v
                          JENKINS
                             |
                  +----------+----------+
                  |                     |
                  v                     v
            Source Validation      Automated Tests
                  |                     |
                  +----------+----------+
                             |
                             v
                     DOCKER IMAGE BUILD
                             |
                   +---------+---------+
                   |                   |
                   v                   v
              Frontend Image      Backend Image
                   |                   |
                   +---------+---------+
                             |
                             v
                       AMAZON ECR
                             |
                             |
                   Image Version Update
                             |
                             v
                    GITOPS CONFIGURATION
                         IN GITHUB
                             |
                             v
                          ARGO CD
                             |
                      Reconciliation
                             |
                             v
                    KUBERNETES CLUSTER
                         (MINIKUBE)
                             |
               +-------------+-------------+
               |             |             |
               v             v             v
            Frontend       Backend       MongoDB
               |             |
               +-------------+
                             |
                             v
                   APPLICATION VERIFICATION
                             |
                             v
                  MONITORING & OBSERVABILITY
                             |
                     +-------+-------+
                     |               |
                     v               v
                 Prometheus        Grafana
```

This diagram represents the intended integrated release architecture. Individual implementation details and verification evidence are recorded in the subsequent documents.

## 3. Architecture Components and Responsibilities

### 3.1 GitHub — Source Control

GitHub is the central version-control platform for the project.

It stores the application source code, Docker-related configuration, Jenkins pipeline definitions, Terraform configuration, Kubernetes manifests, monitoring configuration and project documentation.

It also provides the version-control mechanism used to identify application releases.

A release tag identifies the source revision that Jenkins should build. This makes it possible to trace a deployed application version back to the exact source commit from which it was created.

The repository also stores the desired Kubernetes deployment configuration used by Argo CD.

### 3.2 Jenkins — Continuous Integration and Artifact Delivery

Jenkins automates the build and release process.

The pipeline is responsible for:

1. Detecting the release event.
2. Checking out the intended source revision.
3. Installing application dependencies.
4. Validating application source code.
5. Running automated tests.
6. Building frontend and backend Docker images.
7. Tagging the images with release and source identifiers.
8. Publishing the images to Amazon ECR.
9. Updating the GitOps deployment configuration.

The pipeline must build the exact commit associated with the release tag rather than an unrelated or subsequently updated branch revision.

Jenkins is responsible for preparing and publishing the application artifacts. It is not the controller responsible for continuously reconciling the live Kubernetes workloads.

### 3.3 Docker — Application Containerization

Docker packages the frontend and backend applications into container images.

The application is separated into independently built components:

- Frontend container image.
- Backend container image.

This separation allows each application component to be built, versioned, distributed and deployed independently.

The images are tagged using release identifiers and source commit identifiers to support traceability.

### 3.4 Amazon Elastic Container Registry — Artifact Storage

Amazon ECR stores the container images produced by Jenkins.

The registry provides a central location from which the Kubernetes environment can retrieve the application images.

The release process records:

- Image repository.
- Release version tag.
- Source commit tag.
- Image digest.

An image tag provides a human-readable identifier, while the digest identifies the exact image content.

Recording the digest strengthens artifact traceability because tags can be changed or reused, whereas a digest identifies a specific image.

### 3.5 GitOps — Declarative Deployment Configuration

GitOps manages the desired deployment state through configuration stored in Git.

After Jenkins publishes the application images, the deployment configuration is updated to reference the new image versions.

The updated configuration is committed and pushed to GitHub.

This creates a clear separation between:

- Building and publishing application artifacts.
- Declaring which artifacts should run in the Kubernetes environment.

The GitOps repository becomes the source of truth for the desired application deployment configuration.

### 3.6 Argo CD — Continuous Delivery

Argo CD monitors the configured Git repository and compares the desired deployment state with the live Kubernetes environment.

When a deployment configuration change is detected, Argo CD reconciles the cluster with the desired state according to the configured synchronization policy.

The Expense Tracker Argo CD Application was configured to monitor:

```text
Repository:
https://github.com/Medonati/expense-tracker-devops

Target Revision:
HEAD

Manifest Path:
kubernetes

Destination:
https://kubernetes.default.svc

Namespace:
default
```

The application was configured for automated synchronization and self-healing, with automated pruning disabled.

Argo CD is responsible for deployment reconciliation. A successful Jenkins build or Git push does not, by itself, prove that the application has been successfully deployed.

### 3.7 Kubernetes — Application Runtime

Kubernetes runs and manages the containerized application.

The Expense Tracker environment contains three principal application components:

| Component | Responsibility |
|---|---|
| Frontend | Provides the user interface |
| Backend | Handles application logic and API requests |
| MongoDB | Stores application data |

Kubernetes resources manage the deployment and availability of these components.

The practical work included:

- Deployments and replicas.
- Services and application communication.
- Configuration and environment settings.
- Health probes.
- Application scaling.
- Rollout verification.
- Troubleshooting pod startup and readiness.

The backend was scaled to two replicas during the later operational work. The observed Deployment status was `2/2`.

### 3.8 Monitoring and Observability

Monitoring and observability provide visibility into the behaviour of the running application and its supporting environment.

The monitoring layer is intended to help answer questions such as:

- Is the application available?
- Are the application components healthy?
- Are workloads restarting unexpectedly?
- Are metrics being collected?
- Are there errors that require investigation?
- Can an operational issue be identified and traced?

Prometheus is used for metrics collection, while Grafana provides dashboards and visualisation.

Application logs and Kubernetes events also provide important troubleshooting evidence.

The detailed implementation and verification of monitoring are documented separately.

## 4. Complete Release and Deployment Lifecycle

The integrated workflow can be divided into six major stages.

### Stage 1 — Source Code and Release Identification

A developer makes and commits an application change to GitHub.

When a release is ready, a version tag is created and pushed.

For example:

```bash
git tag v1.0.8
git push origin v1.0.8
```

The release tag identifies the source revision that should enter the release pipeline.

### Stage 2 — Continuous Integration

Jenkins detects the release event and checks out the corresponding source revision.

The pipeline performs the configured validation and testing activities.

The December 2, 2026 release evidence includes:

```text
npm ci
npm run validate
npm test
```

The validation command used:

```text
node --check app.js
```

The automated test execution reported:

```text
PASS tests/ready.test.js
PASS tests/health.test.js

Test Suites: 2 passed, 2 total
Tests:       2 passed, 2 total
```

The pipeline proceeds to image construction after the configured checks succeed.

### Stage 3 — Container Image Build and Publication

Jenkins builds the frontend and backend images.

The images receive release and source identifiers.

For the `v1.0.8` release, the recorded tags included:

```text
1.0.8
ea67c89
```

The images are then pushed to their respective Amazon ECR repositories.

The resulting image digests are retained as release evidence.

### Stage 4 — GitOps Configuration Update

After publishing the images, Jenkins updates the Kubernetes deployment configuration to reference the new image versions.

The updated configuration is committed and pushed to GitHub.

For the `v1.0.8` release, the recorded GitOps commit was:

```text
df63879
```

Commit message:

```text
chore(gitops): deploy Expense Tracker 1.0.8
```

This commit represents the deployment configuration update.

It should not initiate another application release build. The release tag is the release signal; the GitOps commit is the deployment handoff.

### Stage 5 — Argo CD Reconciliation and Kubernetes Deployment

Argo CD detects the GitOps configuration change.

It compares the desired configuration in Git with the live cluster state and applies the required changes.

Kubernetes then retrieves the referenced container images and manages the application workloads.

Deployment verification should include:

- Argo CD synchronization status.
- Argo CD application health.
- Kubernetes Deployment availability.
- Pod readiness and running status.
- Application health and readiness endpoints.
- Actual application behaviour.

### Stage 6 — Monitoring and Operational Verification

After deployment, the application must be checked beyond the success of the CI pipeline and GitOps synchronization.

Operational verification includes inspecting:

- Application responses.
- Backend health and readiness.
- Pod restarts.
- Kubernetes events.
- Application logs.
- Prometheus metrics and targets.
- Grafana dashboards and alerts.

A successful deployment should be supported by evidence from the running environment.

## 5. Separation of CI and CD Responsibilities

An important engineering principle in this architecture is the separation between Continuous Integration and Continuous Delivery.

| Area | Jenkins | Argo CD |
|---|---|---|
| Source checkout | Yes | Reads configured Git source |
| Application validation | Yes | No |
| Automated application tests | Yes | No |
| Docker image build | Yes | No |
| Image publication to ECR | Yes | No |
| Deployment configuration update | Yes, through GitOps handoff | Reads the updated configuration |
| Kubernetes reconciliation | No direct ownership | Yes |
| Deployment health observation | Pipeline can perform checks | Reports application and resource health |

This separation prevents two systems from competing to control the same deployment process.

Jenkins produces the artifacts and updates the desired deployment configuration. Argo CD manages the reconciliation of that configuration into Kubernetes.

## 6. Important Architecture Considerations

### 6.1 Release Tags and GitOps Commits Must Have Different Roles

The release tag identifies a new application release.

The GitOps commit identifies a change to the desired deployment configuration.

If every GitOps commit triggers another release pipeline, the process can create unnecessary builds or a release loop.

The pipeline trigger configuration must therefore distinguish between application release events and deployment configuration updates.

### 6.2 Build the Exact Release Revision

A release must be reproducible and traceable.

Jenkins should check out the exact commit associated with the release tag. Building an unrelated branch HEAD could produce an artifact that does not correspond to the intended release.

### 6.3 Avoid Competing Deployment Owners

Kustomize and Helm are both capable of managing Kubernetes configuration, but they should not independently manage the same resources at the same time.

The active Argo CD Application source and manifest path must establish which deployment mechanism owns the resources being released.

Separate Argo CD Applications may use different paths, but their resource ownership must be clear.

### 6.4 Keep Infrastructure Provisioning Separate

Terraform manages infrastructure provisioning and changes.

The application release pipeline should not automatically apply infrastructure changes simply because a new application version is being released.

Infrastructure changes should have their own review, validation and controlled execution process.

### 6.5 Distinguish Lab Implementation from Production Readiness

The project uses Minikube as its Kubernetes environment.

This provides a practical environment for demonstrating container orchestration, GitOps, deployment verification and operational troubleshooting.

However, a successful local implementation does not automatically establish production readiness.

A real production environment would require additional consideration of high availability, disaster recovery, network security, secret management, access control, resource capacity and operational resilience.

## 7. Release Evidence — Version 1.0.8

The following identifiers were recorded during the December 2, 2026 release exercise.

| Item | Recorded Value |
|---|---|
| Release tag | `v1.0.8` |
| Source commit | `ea67c89` |
| Backend image tags | `1.0.8`, `ea67c89` |
| Frontend image tags | `1.0.8`, `ea67c89` |
| GitOps commit | `df63879` |
| GitOps commit message | `chore(gitops): deploy Expense Tracker 1.0.8` |

**Backend image digest**

```text
sha256:c6df5e714319e8affc8d7f9c706c86ec31cf213cb5335bf36dc3ab9fa524f371
```

**Frontend image digest**

```text
sha256:31c7e19fed5b8f95a218a709158d255c5c75bfed67624cde853990a65c791fa7
```

These identifiers establish the source and artifact traceability recorded for the release. Final cluster-side verification is treated as a separate operational checkpoint.

## 8. Architecture Verification Checklist

The following checklist provides the verification points for the complete architecture.

### Source and CI

- [ ] Release tag points to the intended source commit.
- [ ] Jenkins checks out the exact tagged revision.
- [ ] Dependency installation completes successfully.
- [ ] Source validation passes.
- [ ] Automated tests pass.
- [ ] Configured security checks and their outcomes are documented.

### Artifact Management

- [ ] Frontend image builds successfully.
- [ ] Backend image builds successfully.
- [ ] Images receive the intended release and commit tags.
- [ ] Images are pushed to the correct ECR repositories.
- [ ] Image digests are recorded.

### GitOps and Continuous Delivery

- [ ] Jenkins updates the intended deployment configuration.
- [ ] GitOps changes are committed and pushed.
- [ ] GitOps commits do not trigger another release build.
- [ ] Argo CD detects the updated revision.
- [ ] The intended Argo CD Application owns the deployment resources.
- [ ] Application synchronization and health are verified.

### Kubernetes and Application

- [ ] Frontend Deployment is available.
- [ ] Backend Deployment is available.
- [ ] MongoDB is running.
- [ ] Pods are ready.
- [ ] Application health endpoint responds successfully.
- [ ] Application readiness endpoint reflects database readiness.
- [ ] The deployed image references match the intended release.

### Monitoring and Operations

- [ ] Prometheus targets are verified.
- [ ] Relevant metrics are available.
- [ ] Grafana dashboards are verified.
- [ ] Logs and Kubernetes events can be inspected.
- [ ] Operational failures and recovery procedures are documented.

## 9. Conclusion

The production-like architecture brings the individual DevOps practices from the previous volumes into one connected application delivery workflow.

The important outcome is not simply the use of Jenkins, Docker, ECR, Argo CD or Kubernetes individually. It is the ability to understand how each component contributes to the complete lifecycle of an application release.

A reliable release must be traceable from source code to container artifact, from artifact to deployment configuration, and from deployment configuration to the running application.

The next document examines one particularly important part of this architecture: how the backend application starts, establishes database connectivity and communicates its health and readiness to Kubernetes.