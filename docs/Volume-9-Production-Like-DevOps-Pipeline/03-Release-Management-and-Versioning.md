# 03 — Release Management and Versioning

## 1. Introduction

Release management is the process of controlling how application changes are identified, packaged, versioned, and delivered.

In a production-like DevOps pipeline, every release should be traceable. We should be able to identify:

- The source-code revision used for the release.
- The release version assigned to the application.
- The Docker images produced during the build.
- The image tags and digests published to the registry.
- The GitOps configuration change that initiated deployment.
- The version of the application intended to run in Kubernetes.

In this project, Git tags, Docker image tags, image digests, Jenkins, Amazon ECR, and GitOps work together to provide release traceability.

## 2. Understanding Semantic Versioning

Semantic Versioning (SemVer) provides a standard approach to assigning version numbers to software releases.

The standard format is:

`MAJOR.MINOR.PATCH`

Each component represents a different type of change.

| Component | Meaning | Example |
|---|---|---|
| MAJOR | Introduces incompatible changes | 2.0.0 |
| MINOR | Introduces backward-compatible functionality | 1.1.0 |
| PATCH | Introduces backward-compatible bug fixes | 1.0.9 |

For example:

- `1.0.8` represents a specific application release.
- `1.0.9` could represent a subsequent bug-fix release.
- `1.1.0` could introduce new backward-compatible functionality.
- `2.0.0` could introduce breaking changes.

Using semantic versioning makes it easier for developers and operations teams to identify and understand application releases.

## 3. Git Tags as Release Identifiers

Git tags allow us to attach a recognizable identifier to a specific commit in the repository.

Unlike branches, which continue moving as new commits are added, a release tag identifies a particular point in the repository's history.

For this project, the release identifier was:

`v1.0.8`

The tag identifies the source-code revision used to produce the release.

To list available tags:

```bash
git tag
```

To inspect a particular release tag:

```bash
git show v1.0.8
```

To identify the current commit:

```bash
git rev-parse HEAD
```

To verify whether the current checkout is exactly at a release tag:

```bash
git describe --tags --exact-match
```

Expected output:

```text
v1.0.8
```

The Jenkins release pipeline used the Git tag to identify the version being built.

**Why this matters:** A release tag provides a stable reference to the source code used for a particular application release.

## 4. Connecting the Release Version to the Source Commit

A version number alone does not identify the exact source-code revision used to build an application.

For this reason, the pipeline also captures the Git commit SHA.

During the `v1.0.8` release, the following information was recorded:

| Release information | Value |
|---|---|
| Git release tag | `v1.0.8` |
| Application version | `1.0.8` |
| Short commit SHA | `ea67c89` |
| Full commit SHA | `ea67c899cc2813d7100eae167a72e4ded96a17bb` |
| Commit message | `fix(backend): decouple server startup from database readiness` |

The pipeline obtained the release version using:

```bash
git describe --tags --exact-match
```

It obtained the short commit SHA using:

```bash
git rev-parse --short=7 HEAD
```

The full commit SHA was obtained using:

```bash
git rev-parse HEAD
```

This allowed Jenkins to associate the application release with the exact source-code revision.

**Why this matters:** If a problem occurs after deployment, the team can identify the precise source revision responsible for the deployed application.

## 5. Docker Image Versioning

After identifying the release version and source commit, Jenkins builds Docker images for the frontend and backend.

Each image receives two tags:

1. The application release version.
2. The short Git commit SHA.

For the `v1.0.8` release:

| Component | Release tag | Commit tag |
|---|---|---|
| Backend | `1.0.8` | `ea67c89` |
| Frontend | `1.0.8` | `ea67c89` |

The release version is human-readable and identifies the application release.

The commit SHA tag connects the image to the source-code revision that produced it.

### Backend image build

The pipeline executed:

```bash
docker build \
  --build-arg VERSION=1.0.8 \
  --build-arg GIT_COMMIT=ea67c899cc2813d7100eae167a72e4ded96a17bb \
  --build-arg BUILD_DATE=2026-12-02T11:35:21Z \
  -t expense-tracker-dev-backend:1.0.8 \
  -t expense-tracker-dev-backend:ea67c89 \
  -f docker/backend/Dockerfile \
  app/backend
```

### Frontend image build

The frontend image was built using:

```bash
docker build \
  -t expense-tracker-dev-frontend:1.0.8 \
  -t expense-tracker-dev-frontend:ea67c89 \
  -f docker/frontend/Dockerfile \
  app/frontend
```

The backend build also included build arguments for the version, commit SHA, and build date.

These values provide additional release metadata that can be embedded into the resulting image.

**Why this matters:** Docker image tags make it possible to identify and retrieve the correct application image during deployment.

## 6. Image Digests and Artifact Identity

Docker image tags are useful identifiers, but they are not inherently immutable. A tag can be reassigned to reference another image.

An image digest provides a content-based identifier for an image.

During the `v1.0.8` release, the following image digests were recorded:

| Component | Image digest |
|---|---|
| Backend | `sha256:c6df5e714319e8affc8d7f9c706c86ec31cf213cb5335bf36dc3ab9fa524f371` |
| Frontend | `sha256:31c7e19fed5b8f95a218a709158d255c5c75bfed67624cde853990a65c791fa7` |

The difference is important:

- **Image tag:** A readable reference that can be reassigned.
- **Image digest:** A content-based identifier that identifies the image artifact.

For stronger production traceability, deployments can reference images by digest rather than relying exclusively on tags.

For example:

```text
registry/repository@sha256:<image-digest>
```

This is an example of digest-based image referencing, not a claim that the Kubernetes manifests used this method during the `v1.0.8` release.

**Why this matters:** Image digests help ensure that the artifact being deployed is the exact artifact that was built and published.

## 7. Publishing Versioned Images to Amazon ECR

After building the images, Jenkins authenticated with Amazon ECR and published the frontend and backend artifacts.

The registry used in the release was:

`748241639517.dkr.ecr.us-east-1.amazonaws.com`

Jenkins authenticated using:

```bash
aws ecr get-login-password --region us-east-1 | \
docker login \
  --username AWS \
  --password-stdin \
  748241639517.dkr.ecr.us-east-1.amazonaws.com
```

The images were tagged with their ECR repository names and pushed to the registry.

The release published both:

- Version tag: `1.0.8`
- Commit tag: `ea67c89`

The pushes completed successfully.

This made the versioned images available for the deployment stage.

**Why this matters:** Amazon ECR acts as the centralized container image registry from which deployment environments can retrieve application images.

## 8. Application Release Versus GitOps Deployment Commit

An important distinction in this pipeline is that the application release and the GitOps deployment update are two separate Git events.

The application release begins with a tagged source-code commit.

Jenkins then builds and publishes the corresponding Docker images.

After publishing the images, Jenkins updates the Kubernetes desired-state configuration to reference the new release.

For the `v1.0.8` release, Jenkins executed:

```bash
python3 ../scripts/update-kustomize-images.py 1.0.8
```

It then validated the rendered Kubernetes manifests:

```bash
kubectl kustomize kubernetes/
```

After validating the change, Jenkins committed the updated configuration:

```bash
git add kubernetes/kustomization.yaml

git commit -m "chore(gitops): deploy Expense Tracker 1.0.8"
```

The resulting GitOps commit was:

`df63879`

The commit was successfully pushed to the repository's `main` branch.

This establishes two separate identifiers:

| Identifier | Purpose |
|---|---|
| `v1.0.8` | Identifies the application release and source-code revision |
| `df63879` | Identifies the GitOps configuration change requesting deployment |

Argo CD monitors the GitOps repository and reconciles the Kubernetes environment against the desired state defined in the repository.

This separation is important because Jenkins is responsible for building and publishing application artifacts, while Argo CD is responsible for reconciling the Kubernetes deployment state.

**Why this matters:** Separating application releases from deployment configuration changes improves traceability and prevents deployment from becoming dependent on manually changing running workloads.

## 9. Release Traceability

The `v1.0.8` release provides a practical example of how all the release identifiers connect.

The release flow was:

1. **Source identification:** Git tag `v1.0.8` identified the release source commit `ea67c89`.
2. **CI execution:** Jenkins checked out the tagged source revision and performed dependency installation, validation, and tests.
3. **Image creation:** Jenkins built frontend and backend Docker images using the release version and commit SHA as tags.
4. **Artifact publishing:** The images were pushed to Amazon ECR, and their digests were recorded.
5. **GitOps update:** Jenkins updated the Kubernetes image references and created GitOps commit `df63879`.
6. **Deployment reconciliation:** Argo CD detected the GitOps change and reconciled the Kubernetes environment.

This establishes a traceable relationship between the original source code, the built artifacts, and the deployment configuration.

## 10. Release Management Best Practices

The following practices help maintain reliable and traceable application releases.

### 10.1 Use meaningful release versions

Follow semantic versioning and assign release numbers according to the nature of the changes.

### 10.2 Build from an exact Git tag

The release pipeline should check out the exact tagged commit instead of building from an arbitrary branch state.

### 10.3 Avoid relying on `latest`

Using `latest` can make it difficult to identify which version is running.

Prefer explicit version tags and record image digests.

### 10.4 Preserve source-to-artifact traceability

Every image should be associated with its source commit and application release version.

### 10.5 Validate before deployment

The pipeline should complete the required validation, testing, and security checks before publishing or deploying an artifact.

### 10.6 Keep deployment configuration under Git control

Kubernetes desired-state changes should be committed to the GitOps repository so that Argo CD can reconcile them.

### 10.7 Maintain a rollback path

Previous known-good application versions should remain identifiable and retrievable.

Rollback should use a known-good artifact and a controlled change to the desired deployment state.

## 11. Release Verification Commands

The following commands can be used to inspect release information and verify image identities.

**Inspect Git tags:**

```bash
git tag
```

**Inspect the release tag:**

```bash
git show v1.0.8
```

**Identify the current commit:**

```bash
git rev-parse HEAD
```

**Identify the current release tag:**

```bash
git describe --tags --exact-match
```

**List local Docker images:**

```bash
docker images
```

**Inspect a local Docker image:**

```bash
docker inspect expense-tracker-dev-backend:1.0.8
```

**Inspect images in Amazon ECR:**

```bash
aws ecr describe-images \
  --repository-name expense-tracker-dev-backend \
  --region us-east-1
```

**Inspect the frontend repository:**

```bash
aws ecr describe-images \
  --repository-name expense-tracker-dev-frontend \
  --region us-east-1
```

These commands help verify release tags, image metadata, and published artifacts.

## 12. Conclusion

Release management and versioning provide the foundation for reliable software delivery.

In this project, the `v1.0.8` release demonstrated how a Git tag can identify a source-code revision, how Jenkins can build and publish versioned Docker images to Amazon ECR, and how a GitOps commit can communicate the desired application version to Argo CD.

The release process also introduced image digests as a stronger mechanism for artifact identification.

Together, these practices improve deployment traceability, reproducibility, accountability, and rollback readiness.

The next stage focuses on the Jenkins CI pipeline, examining how the pipeline automates source checkout, dependency installation, validation, testing, image building, and artifact publishing.