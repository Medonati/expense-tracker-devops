# 06 — GitOps Deployment Handoff and Automated Synchronization

## 1. Introduction

GitOps is an operational approach where Git serves as the source of truth for the desired state of an application and its infrastructure.

In this project, Jenkins builds and publishes the application images, updates the Kubernetes configuration in Git, and pushes the change to GitHub.

Argo CD monitors the repository and reconciles the Kubernetes environment against the desired configuration.

This creates a clear separation between the CI process, which builds artifacts, and the CD process, which manages deployment.

## 2. Jenkins-to-GitOps Handoff

After successfully building and publishing the `v1.0.8` frontend and backend images, Jenkins updated the Kubernetes image references.

The update was performed using:

```bash
python3 ../scripts/update-kustomize-images.py 1.0.8
```

Jenkins validated the rendered manifests:

```bash
kubectl kustomize kubernetes/
```

It then committed and pushed the change:

```bash
git add kubernetes/kustomization.yaml

git commit -m "chore(gitops): deploy Expense Tracker 1.0.8"
```

The resulting GitOps commit was:

`df63879`

This commit represented the new desired application version.

## 3. Argo CD and Manual Synchronization

Initially, Argo CD synchronization required manual intervention.

When a change was pushed to GitHub, Argo CD detected that the repository's desired state differed from the live Kubernetes state and displayed the application as `OutOfSync`.

An administrator then had to initiate synchronization through the Argo CD interface or CLI.

Although this approach provides control over when deployments happen, it introduces an additional manual step into the delivery process.

It also means that a successful Jenkins pipeline and GitOps commit do not automatically guarantee that the application will be deployed.

## 4. Why We Moved from Manual to Automated Synchronization

We moved to automated synchronization to remove the unnecessary manual deployment step and establish a continuous GitOps delivery workflow.

The reasons included:

- **Reduced manual intervention:** Administrators no longer need to initiate every synchronization after a Git change.
- **Faster delivery:** Once Jenkins pushes a valid desired-state update, Argo CD can automatically reconcile the cluster.
- **Consistency:** Deployments follow the configuration stored in Git rather than depending on someone remembering to trigger synchronization.
- **Improved GitOps practice:** Git becomes the source of truth, and Argo CD continuously works to make the live environment match the desired state.
- **Reduced human error:** The process eliminates the risk of forgetting to synchronize after a successful release.

The change also made the delivery process more closely resemble a production GitOps workflow.

## 5. Configuring Automated Synchronization

The Argo CD Application was configured with an automated synchronization policy.

The relevant configuration is:

```yaml
spec:
  syncPolicy:
    automated:
      prune: false
      selfHeal: true
```

The settings have different responsibilities:

| Setting | Behaviour |
|---|---|
| `automated` | Allows Argo CD to synchronize detected Git changes automatically. |
| `prune: false` | Prevents automatic deletion of live resources that are removed from Git. |
| `selfHeal: true` | Allows Argo CD to correct live configuration changes that drift from Git. |

We deliberately retained `prune: false` rather than enabling automatic resource deletion.

This provides additional protection against accidentally deleting Kubernetes resources simply because they were removed from the desired-state repository.

## 6. Understanding Automated Sync and Self-Healing

Automated synchronization and self-healing are related but different behaviours.

**Automated synchronization** responds to changes in the Git repository.

For example, when Jenkins updates the frontend image version in the Kubernetes configuration and pushes the change, Argo CD detects the difference and automatically synchronizes the application.

**Self-healing** responds to changes made directly to the live Kubernetes environment.

For example, if someone manually changes a Deployment outside Git, Argo CD can detect the drift and restore the configuration to