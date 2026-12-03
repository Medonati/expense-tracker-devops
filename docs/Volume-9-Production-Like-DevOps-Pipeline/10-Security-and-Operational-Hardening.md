# 10 — Security and Operational Hardening

## 1. Introduction

Security is an essential part of a production-like DevOps pipeline. Applications, container images, infrastructure, and deployment processes must be protected against unauthorized access and avoidable security risks.

In this project, security considerations span AWS credentials, Jenkins, Docker images, Amazon ECR, Kubernetes, and application dependencies.

## 2. Credential and Secret Management

Credentials should never be hardcoded into application source code, Dockerfiles, or Git repositories.

The project follows the principle of using IAM permissions and temporary AWS credentials instead of embedding long-lived access keys in application code.

Important practices include:

- Avoid committing passwords, API keys, and access tokens to Git.
- Use IAM roles and temporary credentials where supported.
- Restrict access to Jenkins credentials.
- Avoid exposing sensitive values in pipeline logs.
- Store application secrets using appropriate secret-management mechanisms.

These practices reduce the risk of credentials being exposed through source code or build output.

## 3. AWS IAM and Least Privilege

The principle of least privilege means granting users and services only the permissions required to perform their responsibilities.

For this project, Jenkins requires permissions to interact with AWS services involved in the image publishing process.

These permissions should be limited to the required ECR repositories and actions rather than granting unrestricted AWS access.

Kubernetes and other infrastructure components should also use appropriately scoped permissions.

## 4. Container Image Security

Docker images are important deployment artifacts and should be checked for security issues before being released.

Important practices include:

- Use trusted base images.
- Keep base images and application dependencies updated.
- Avoid including unnecessary packages in container images.
- Do not include credentials in image layers.
- Scan images for known vulnerabilities.
- Use explicit image versions and record image digests.

Image scanning helps identify vulnerable operating-system packages and application dependencies before deployment.

## 5. Dependency Security Findings

During the Jenkins `v1.0.8` pipeline execution, the npm audit summary reported:

| Severity | Findings |
|---|---:|
| Low | 5 |
| Moderate | 14 |
| High | 16 |
| Critical | 4 |
| **Total** | **39** |

These findings were reported during dependency installation.

A successful Jenkins pipeline does not mean that the reported vulnerabilities were resolved.

They should be investigated to determine the affected packages, available fixes, and potential impact on the application.

Future pipeline improvements should include an appropriate dependency security gate with clearly defined failure criteria.

## 6. Jenkins and Docker Credential Security

During the ECR authentication process, Jenkins displayed a warning that Docker credentials were stored unencrypted in:

```text
/var/lib/jenkins/.docker/config.json
```

Although image authentication and publishing succeeded, storing registry credentials in this manner presents an operational security concern.

Possible improvements include:

- Using Jenkins credential management.
- Using short-lived authentication tokens.
- Restricting access to Jenkins configuration files.
- Avoiding credential exposure in console logs.
- Implementing an appropriate credential-helper mechanism.

## 7. Kubernetes Security Considerations

Kubernetes security involves protecting cluster resources, workloads, service accounts, and application secrets.

Important practices include:

- Apply Role-Based Access Control (RBAC).
- Restrict permissions assigned to service accounts.
- Avoid exposing sensitive information in Kubernetes manifests.
- Use appropriate resource and network restrictions.
- Apply security-conscious container configurations.
- Keep deployment permissions separate from unnecessary administrative privileges.

The project also included GitOps access-control exercises involving developer permissions, AppProject restrictions, and bootstrap secret removal.

## 8. Operational Hardening Priorities

The following improvements should be considered as the project moves closer to a production environment:

1. Investigate and remediate the npm dependency vulnerabilities.
2. Improve Jenkins Docker credential handling.
3. Introduce container image vulnerability scanning as a pipeline quality gate.
4. Enforce least-privilege IAM and Kubernetes permissions.
5. Review application secret storage and access.
6. Establish image retention and lifecycle policies.
7. Review logging to ensure sensitive information is not exposed.

These improvements should be implemented and verified before being described as completed security controls.

## 9. Conclusion

Security and operational hardening must be considered throughout the DevOps lifecycle rather than treated as a final deployment activity.

This project applied important security principles involving IAM, credentials, container images, Jenkins, Kubernetes, and GitOps access control.

The Jenkins dependency audit and Docker credential warning also highlighted areas requiring further improvement.

Addressing these findings will strengthen the security, reliability, and maintainability of the Expense Tracker delivery pipeline.