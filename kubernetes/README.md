# Kubernetes Deployment Configuration

This directory contains Kubernetes manifests for the Expense Tracker application and its supporting services.

## Resources

| Path | Purpose |
|---|---|
| `backend/` | Backend ConfigMap, Deployment and Service |
| `frontend/` | Frontend Deployment, Service and Ingress |
| `mongodb/` | MongoDB Deployment, Service and PersistentVolumeClaim |
| `kustomization.yaml` | Kustomize resource composition and image tag overrides |
| `gitops-pruning-demo.yaml` | Resource used for a GitOps pruning exercise |

The Kustomize file currently composes the backend, frontend and MongoDB resources and includes the pruning demonstration manifest. Review that inclusion deliberately before applying the complete configuration to another environment.

## Deployment model

The manifests describe a multi-component Kubernetes deployment:
- Frontend traffic is exposed through a Kubernetes Service and an Ingress resource.
- Backend configuration is supplied through a ConfigMap and Secret references.
- MongoDB uses a PersistentVolumeClaim for storage.
- Kustomize centralizes resource composition and image version overrides.

## Lab context

These manifests were exercised in a local Minikube environment and integrated with Argo CD during the GitOps and capstone volumes. They are learning and portfolio artifacts, not a production-ready cluster specification.

Before applying them in a different cluster, review image registry access, Secret creation, storage class availability, Ingress controller installation, resource requests and limits, network policy and environment-specific values.

## Useful commands

```bash
# Render the composed manifests without applying them
kubectl kustomize kubernetes/

# Inspect resources in the active cluster
kubectl get deployments,services,pods,pvc

# Inspect a rollout
kubectl rollout status deployment/backend
```

Run cluster commands only when the intended Kubernetes context is selected.
