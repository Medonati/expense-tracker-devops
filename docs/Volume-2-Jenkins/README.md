# Volume 2 — Jenkins and Continuous Integration

## Overview

This volume documents Jenkins as the Continuous Integration platform for the Expense Tracker delivery workflow. It covers pipeline architecture, Pipeline as Code, source validation, automated tests, Docker integration, credential handling and artifact publishing.

## What the volume covers

- Jenkins architecture, administration and tool configuration.
- Pipeline jobs and Pipeline as Code.
- Jenkinsfiles and pipelines from source control.
- Dependency installation and source validation.
- Automated tests and pipeline troubleshooting.
- Docker image build and artifact verification.
- Registry authentication, Jenkins credentials and image publishing.

## Pipeline context

The repository contains more than one pipeline definition. `Jenkinsfile` documents the Docker Hub publishing workflow, while `Jenkinsfile.ecr` contains the ECR and GitOps-oriented workflow used in the later capstone. Do not assume the two files describe the same execution path; use the pipeline file and build evidence for the specific run being discussed.

The later capstone release flow includes validation and tests, frontend/backend image builds, ECR publishing and a GitOps configuration handoff. See [Volume 9](../Volume-9-Production-Like-DevOps-Pipeline/README.md).

## Key engineering lessons

- CI should automate a process whose steps and expected outcomes are understood.
- A passing validation or test stage is distinct from a successful deployment.
- Credentials belong in Jenkins' credential mechanism, not source files.
- Building an image and publishing it to a registry are separate operations.
- Pipeline logs are evidence and should be used to investigate failures.

## Documentation

The individual chapter files preserve pipeline evolution, automated testing, artifact stages and troubleshooting. See [the handbook index](../README.md) for the complete nine-volume sequence.

## Outcome

**Volume 2 — Jenkins and Continuous Integration: Completed.**

The Jenkins implementation established automated validation and artifact publishing workflows, later extended through ECR integration and the GitOps-driven capstone release pipeline.
