# DevOps Engineering Handbook

This handbook records the nine completed volumes of the Expense Tracker DevOps mentorship. It is organized as an engineering record: concepts, implementation, experiments, observations, troubleshooting, architecture and evidence.

The handbook is not a list of commands. Each milestone is intended to explain the engineering problem first, then the design and implementation used to address it.

## Volume index

| Volume | Focus | Documentation |
|---|---|---|
| 1 | Docker Fundamentals | [Volume 1](Volume-1-Docker/README.md) |
| 2 | Jenkins and Continuous Integration | [Volume 2](Volume-2-Jenkins/README.md) |
| 3 | Artifact Management and Versioning | [Volume 3](Volume-3-Artifact-Management/README.md) |
| 4 | Infrastructure as Code with Terraform | [Volume 4](Volume-4-Infrastructure-as-Code/README.md) |
| 5 | Frontend and Full-Stack Integration | [Volume 5](Volume-5-Frontend-and-Full-Stack-Integration/README.md) |
| 6 | Kubernetes and Container Orchestration | [Volume 6](Volume-6-Kubernetes-and-Container-Orchestration/README.md) |
| 7 | Monitoring and Observability | [Volume 7](Volume-7-Monitoring-and-Observability/) |
| 8 | GitOps with Argo CD | [Volume 8](Volume-8-GitOps/README.md) |
| 9 | Production-Like DevOps Pipeline | [Volume 9](Volume-9-Production-Like-DevOps-Pipeline/README.md) |

## Supporting project references

- [Project state](00-project-state.md) — repository scope, environment context and current portfolio status.
- [DevOps roadmap](DEVOPS-ROADMAP.md) — the 12-phase mentorship roadmap.
- [Mentor handoff](MENTOR-HANDOFF.md) — teaching approach, collaboration preferences and documentation standards.
- [Lab architecture](lab-architecture.md) — supporting architecture reference.
- [Git workflows](Git/README.md) — Git learning notes.
- [Helm learning notes](../helm/expense-tracker/) — chart implementation and configuration work, where present in the repository.

## How to read the handbook

1. Start with the volume overview to understand the goal and scope.
2. Read the chapters in sequence; later chapters build on earlier concepts.
3. Review diagrams and screenshots as implementation evidence.
4. Pay attention to experiments and troubleshooting notes. They explain observed behaviour, not just the expected happy path.
5. Use the capstone volume to see how the separate practices connect in a release workflow.

## Documentation principles

- Explain why a tool or design is needed before showing its commands.
- Separate observed results from assumptions and expected behaviour.
- Record failures and recovery steps honestly.
- Avoid publishing credentials, tokens, private keys or populated secret values.
- Distinguish local lab exercises from production deployment claims.

**Status:** Nine documentation volumes completed. The repository is now undergoing a portfolio-readiness and consistency review.
