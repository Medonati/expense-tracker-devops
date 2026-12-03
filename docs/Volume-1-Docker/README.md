# Volume 1 — Docker Fundamentals

## Overview

This volume establishes the containerization foundation for the Expense Tracker delivery platform. It documents the architecture and implementation of Docker images, container networking, persistent data, health checks and multi-container application operations, including controlled failure investigation and troubleshooting.

## Topics covered

- Docker fundamentals, images, containers and Dockerfiles.
- Build context, image layers and build optimization.
- Container networking and service discovery.
- Persistent data with Docker volumes.
- Application health checks and the distinction between health and readiness.
- Multi-container workflows with Docker Compose.

## Engineering principles

- Understand before automating.
- Verify before assuming.
- Containers are disposable; persistent data needs its own lifecycle.
- Running is not the same as ready.
- Learn through controlled experiments and evidence.

## Documentation

The chapter files and supporting architecture notes in this directory preserve the detailed implementation and experiments. See [the handbook index](../README.md) for the complete nine-volume engineering implementation.

## Outcome

**Volume 1 — Docker Fundamentals: Completed.**

This volume established the container runtime foundation used by the Jenkins pipelines, artifact workflows, Terraform-managed infrastructure, full-stack deployment and Kubernetes orchestration. It is the first of nine documentation volumes, not the current roadmap phase.
