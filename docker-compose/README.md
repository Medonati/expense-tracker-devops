# Docker Compose Workflows

This directory currently contains this guide; the active Compose definitions are stored at the repository root and under `deploy/` and `monitoring/`.

## Compose files

| File | Role |
|---|---|
| `docker-compose.yml` | Root application stack |
| `compose.dev.yml` | Development-oriented Compose configuration |
| `compose.full.yml` | Additional full-stack Compose configuration |
| `deploy/docker-compose.yml` | Deployment-specific Compose configuration |
| `monitoring/compose.yml` | Prometheus, Node Exporter and Grafana services |

The files represent different workflows and should not be assumed to be interchangeable. Inspect the selected file and its build contexts, environment variables, volumes, networks and health checks before running it.

## Common commands

```bash
# Start the root Compose application
docker compose -f docker-compose.yml up -d

# Inspect running services
docker compose -f docker-compose.yml ps

# Follow service logs
docker compose -f docker-compose.yml logs -f

# Stop the root Compose application
docker compose -f docker-compose.yml down
```

The monitoring stack is combined with the root application configuration by `./scripts/start-stack.sh`. See [monitoring/README.md](../monitoring/README.md) for its external network and volume requirements.
