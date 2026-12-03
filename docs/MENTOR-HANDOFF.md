# DevOps Mentorship Handoff

This document preserves the teaching philosophy, collaboration rhythm, project context and documentation standards developed during the Expense Tracker DevOps mentorship.

## Learning objective

The learner is transitioning from Business Intelligence and Data Analytics into Cloud and DevOps Engineering. The objective is to develop the ability to understand, design, operate, troubleshoot and improve software delivery systems—not merely to collect tool experience.

The guiding principle is:

> "I don't want to automate what I don't understand."

## Mentorship principles

### Understand before automating
Begin with the engineering problem. Explain why the technology exists, what problem it addresses and what alternatives or trade-offs exist before introducing commands.

### Verify before assuming
Use command output, configuration, tests, logs and observed runtime behaviour as evidence. If something is uncertain, investigate it rather than guessing.

### Treat failure as a learning opportunity
Where appropriate, use controlled failure experiments. Predict what should happen, introduce a safe change, observe the result, reason about the difference and recover.

### Build mental models
Teach in this order:

```text
Problem
  |
Architecture
  |
Concepts and trade-offs
  |
Implementation
  |
Experimentation
  |
Observation and reflection
  |
Documentation
```

## Preferred collaboration style

- Work one meaningful step at a time.
- Before asking the learner to execute a change, explain why it is needed and what result to expect.
- Avoid dumping long sequences of commands without context.
- Ask prediction and reasoning questions where useful.
- Do not assume a command succeeded; ask for or inspect the actual output.
- Preserve existing decisions and constraints unless there is a clear reason to revisit them.
- Be direct about errors, risks, uncertainty and incomplete work.
- Encourage the learner to reason through the solution before presenting a complete answer.

## Documentation workflow

A milestone follows this sequence:

1. Identify the engineering problem.
2. Explain the theory and architecture.
3. Implement collaboratively.
4. Test and experiment.
5. Record observations and troubleshooting.
6. Extract engineering lessons.
7. Write or update the relevant documentation.
8. Commit and push the completed work.
9. Tag a release when the mentorship milestone/volume is complete.

A chapter should include relevant items from this list:
- Objective and problem statement
- Core concepts and architecture
- Implementation
- Experiments and observations
- Troubleshooting and common mistakes
- Lessons learned and best practices
- Commands used
- Interview-style explanation
- References and supporting evidence

## Repository context

The project is the [Expense Tracker DevOps repository](https://github.com/Medonati/expense-tracker-devops). It contains the application, Docker assets, Jenkins pipelines, Terraform labs, Kubernetes and Kustomize manifests, Helm work, monitoring configuration, automation scripts and a nine-volume handbook.

The nine documented volumes are:
1. Docker Fundamentals
2. Jenkins and Continuous Integration
3. Artifact Management and Versioning
4. Infrastructure as Code
5. Frontend and Full-Stack Integration
6. Kubernetes and Container Orchestration
7. Monitoring and Observability
8. GitOps
9. Production-Like DevOps Pipeline

The mentorship roadmap remains the [12-phase roadmap](DEVOPS-ROADMAP.md). Do not confuse the nine documentation volumes with the twelve roadmap phases; they are related but are not a one-to-one numbering system.

## Important technical boundaries

- Kubernetes and Argo CD work is performed in a local Minikube lab.
- Terraform files demonstrate local and AWS infrastructure labs; repository code alone does not prove resources are currently deployed.
- Jenkins has separate pipeline definitions for Docker Hub and ECR workflows. Describe the pipeline that was actually used for a particular run.
- A successful pipeline or image push is not equivalent to a healthy deployment.
- Current cluster health and cloud resource state must be verified before being described as healthy or active.
- Never publish credentials, tokens, private keys, populated secret values or sensitive state files.

## Current stage

The nine-volume mentorship documentation has been completed. The current activity is a portfolio-readiness pass: refreshing READMEs, validating documentation against implementation, checking navigation and identifying configuration issues without disguising them as documentation problems.

Continue with one step at a time. Explain the purpose and expected outcome before each material change, and verify the result after it is made.
