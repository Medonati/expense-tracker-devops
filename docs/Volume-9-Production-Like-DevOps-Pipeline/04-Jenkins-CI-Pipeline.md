# 04 — Jenkins CI Pipeline

## 1. Introduction

Continuous Integration (CI) is the practice of frequently integrating code changes into a shared repository and automatically validating those changes.

In this project, Jenkins automates the CI process by executing a pipeline that checks out the application source code, installs dependencies, validates the code, runs tests, builds Docker images, and publishes the resulting artifacts to Amazon ECR.

The objective is to ensure that application changes pass the required checks before their container images are made available for deployment.

## 2. Jenkins Pipeline Workflow

The `v1.0.8` release pipeline followed these stages:

1. Source checkout.
2. Dependency installation.
3. Environment verification.
4. Code validation.
5. Automated testing.
6. Release version identification.
7. Docker image building.
8. Amazon ECR authentication and image publishing.
9. GitOps configuration update.

The pipeline obtained `Jenkinsfile.ecr` from the tagged source commit.

This ensured that the pipeline definition used for the release was associated with the same source revision being built.

## 3. Dependency Installation and Validation

Jenkins installed the backend application dependencies using:

```bash
npm ci
```

The pipeline then performed syntax validation:

```bash
npm run validate
```

In this project, the validation script executed:

```bash
node --check app.js
```

This checks the backend application's JavaScript syntax without running the application.

## 4. Automated Testing

After validation, Jenkins executed:

```bash
npm test
```

The test execution completed successfully:

| Test suite | Result |
|---|---|
| `tests/ready.test.js` | PASS |
| `tests/health.test.js` | PASS |

The tests verified the application's health and readiness behaviour.

The observed results included:

- `/health` returned HTTP 200.
- `/ready` returned HTTP 503 when the database was not ready.

This confirmed that the application could distinguish between process health and database readiness.

## 5. Docker Image Building

After the validation and testing stages passed, Jenkins built the frontend and backend Docker images.

The images were tagged using the application release version and Git commit SHA.

For release `v1.0.8`, the image tags were:

- `1.0.8`
- `ea67c89`

This allowed the resulting images to be associated with the exact source revision used during the build.

## 6. Publishing Images to Amazon ECR

Jenkins authenticated with Amazon ECR using the AWS CLI and Docker.

It then pushed the frontend and backend images to their respective repositories.

Both image publishing operations completed successfully.

The pipeline also recorded the image digests, providing additional artifact traceability beyond Docker tags.

## 7. Jenkins GitOps Handoff

After publishing the images, Jenkins updated the Kubernetes image references in the GitOps repository.

It executed:

```bash
python3 ../scripts/update-kustomize-images.py 1.0.8
```

The rendered Kubernetes manifests were validated using:

```bash
kubectl kustomize kubernetes/
```

Jenkins then committed the configuration change:

```bash
git add kubernetes/kustomization.yaml

git commit -m "chore(gitops): deploy Expense Tracker 1.0.8"
```

The resulting GitOps commit was:

`df63879`

The commit was pushed successfully to the repository's `main` branch.

Argo CD subsequently handled reconciliation of the desired Kubernetes state.

This maintains a clear separation of responsibilities: Jenkins builds and publishes application artifacts, while Argo CD manages Kubernetes deployment reconciliation.

## 8. Pipeline Execution Results

The `v1.0.8` Jenkins pipeline completed successfully.

The following activities were confirmed:

- Tagged source revision checked out successfully.
- Backend dependencies installed.
- JavaScript syntax validation passed.
- Both automated test suites passed.
- Frontend and backend images built successfully.
- Images pushed to Amazon ECR.
- Image digests recorded.
- Kubernetes manifests rendered successfully.
- GitOps configuration committed and pushed.

**Security observation:** The Jenkins build log reported 39 dependency vulnerabilities during the npm audit summary: 5 low, 14 moderate, 16 high, and 4 critical. These findings should be investigated and tracked separately. A successful pipeline execution does not mean these vulnerabilities were resolved.

The Docker login output also warned that credentials were stored unencrypted in the Jenkins Docker configuration file. This is an operational security improvement to address.

## 9. Conclusion

The Jenkins CI pipeline automates the validation, testing, packaging, and publishing stages of the Expense Tracker application.

The successful `v1.0.8` execution demonstrated how Jenkins can build versioned container images from an exact Git release, publish them to Amazon ECR, and update the GitOps repository for Argo CD to reconcile.

This provides a repeatable foundation for application delivery and reduces the need for manual build and publishing operations.

The next document focuses on artifact publishing, registry management, and how the deployment process consumes versioned container images.