# Automation Scripts

This directory contains small helper scripts used by the local application workflow, deployment exercises and GitOps release process.

## Scripts

### `start-stack.sh`
Starts the root application Compose configuration together with the monitoring Compose configuration:

```bash
./scripts/start-stack.sh
```

It runs `docker compose` with `docker-compose.yml` and `monitoring/compose.yml`.

### `deploy.sh`
Accepts a fully qualified image reference, authenticates Docker to the configured Amazon ECR registry, pulls the image, replaces a backend container and checks its `/health` endpoint.

```bash
./scripts/deploy.sh <image-reference>
```

This is a lab deployment helper. It expects AWS CLI credentials, Docker access and the expected Docker network and MongoDB service to be available. Review its environment-specific settings before use.

### `update-kustomize-images.py`
Updates the backend and frontend image tags in `kubernetes/kustomization.yaml`. It accepts a semantic version in `MAJOR.MINOR.PATCH` format and requires exactly one matching entry for each configured image.

```bash
python3 scripts/update-kustomize-images.py 1.0.9
```

Use a version that corresponds to images already built and published. Review the resulting diff before committing it.

## Safety

These scripts can change running containers or deployment configuration. Read the script and confirm the target environment before execution. Do not place credentials in command-line arguments or commit secret values.
