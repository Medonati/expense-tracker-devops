# 05 — Artifact Publishing and Registry Management

## 1. Introduction

Container images are build artifacts produced during the CI process. Once built and validated, they need to be stored in a registry where deployment environments can retrieve them.

In this project, Amazon Elastic Container Registry (ECR) serves as the centralized registry for the Expense Tracker frontend and backend images.

Jenkins is responsible for building and publishing these images, while Kubernetes retrieves them during deployment.

## 2. Amazon ECR Repository Structure

The project uses separate ECR repositories for the application components:

- `expense-tracker-dev-backend`
- `expense-tracker-dev-frontend`

Separating the repositories makes it easier to manage, identify, and retrieve the images independently.

The registry used during the `v1.0.8` release was hosted in the AWS `us-east-1` region.

## 3. Registry Authentication

Jenkins authenticated with ECR using the AWS CLI:

```bash
aws ecr get-login-password --region us-east-1 | \
docker login \
  --username AWS \
  --password-stdin \
  748241639517.dkr.ecr.us-east-1.amazonaws.com
```

This retrieves an authentication token from AWS and passes it to Docker for registry authentication.

The pipeline successfully authenticated before pushing the application images.

## 4. Image Tagging and Publishing

For the `v1.0.8` release, Jenkins published both frontend and backend images using two tags:

| Component | Release tag | Commit tag |
|---|---|---|
| Backend | `1.0.8` | `ea67c89` |
| Frontend | `1.0.8` | `ea67c89` |

The release tag identifies the application version, while the commit tag connects the artifact to its source revision.

Both image publishing operations completed successfully.

## 5. Image Digests and Verification

After publishing, the pipeline recorded the image digests.

| Component | Digest |
|---|---|
| Backend | `sha256:c6df5e714319e8affc8d7f9c706c86ec31cf213cb5335bf36dc3ab9fa524f371` |
| Frontend | `sha256:31c7e19fed5b8f95a218a709158d255c5c75bfed67624cde853990a65c791fa7` |

Digests provide stronger artifact identification than tags because they identify image content rather than a potentially changeable tag.

To inspect images stored in ECR:

```bash
aws ecr describe-images \
  --repository-name expense-tracker-dev-backend \
  --region us-east-1
```

For the frontend:

```bash
aws ecr describe-images \
  --repository-name expense-tracker-dev-frontend \
  --region us-east-1
```

## 6. Registry Security and Lifecycle Management

Container registries should be managed carefully to prevent unauthorized access and unnecessary storage consumption.

Important practices include:

- Use IAM permissions to control who can push, pull, or delete images.
- Avoid embedding AWS credentials in application code or Dockerfiles.
- Retain previous known-good release images to support rollback.
- Use ECR lifecycle policies to manage outdated images.
- Avoid deleting images that are still referenced by active deployments.
- Scan images for vulnerabilities and investigate security findings.

During the Jenkins execution, Docker displayed a warning that registry credentials were stored unencrypted in the Jenkins Docker configuration file. This is an area for future security hardening.

## 7. Conclusion

Amazon ECR provides centralized storage and distribution for the Expense Tracker container images.

The `v1.0.8` release demonstrated how Jenkins builds versioned frontend and backend images, authenticates with ECR, publishes the artifacts, and records their digests.

This ensures that the deployment process can retrieve identifiable application artifacts rather than rebuilding images directly inside the deployment environment.

The next document examines how Jenkins updates Kubernetes deployment configuration through GitOps and how Argo CD consumes those changes.