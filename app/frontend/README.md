# Expense Tracker Frontend

The frontend is the React-based user interface for the Expense Tracker application. It is maintained separately from the Node.js/Express backend and is served by Nginx in the containerized deployment.

## Technology

- React 18
- Create React App / `react-scripts`
- React Router
- Material UI and React Bootstrap
- Axios for HTTP requests
- Nginx for serving the production build and proxying API requests

## Project location

`app/frontend/` contains the React application source, public assets, package manifest and frontend environment files.

The application source is under `src/`. The production Nginx configuration is maintained at `app/frontend/nginx.conf`, and the multi-stage frontend image definition is `docker/frontend/Dockerfile`.

## Local development

From this directory:

```bash
npm ci
npm start
```

Create React App starts the development server. The default development URL is `http://localhost:3000`, unless that port is already in use.

The repository includes `.env.development` with a local API URL setting. Keep environment-specific values appropriate to the environment in which the frontend is being run. Do not place credentials, tokens or other secrets in React environment variables: values embedded in a browser application must be treated as public.

## Available checks and build

Run the frontend test runner:

```bash
npm test
```

Create an optimized production build:

```bash
npm run build
```

The production build is written to the `build/` directory.

## Container and request flow

The frontend Dockerfile uses a multi-stage build:

1. A Node.js build stage installs the locked dependencies and runs `npm run build`.
2. An Nginx runtime stage copies the generated static files into `/usr/share/nginx/html`.
3. The Nginx configuration listens on port 80 and serves the React application.

The Nginx configuration also proxies requests under `/api/` to the Compose/Kubernetes service hostname `backend` on port `3000`. This allows the browser-facing frontend to send API requests through the frontend web server without needing to address the backend container directly.

The `location /` rule falls back to `index.html`, supporting client-side React routes.

## Related project documentation

- [Root project overview](../../README.md)
- [Frontend and full-stack integration — Volume 5](../../docs/Volume-5-Frontend-and-Full-Stack-Integration/README.md)
- [Docker Fundamentals — Volume 1](../../docs/Volume-1-Docker/README.md)
- [Docker Compose workflows](../../docker-compose/README.md)

## Operational boundary

This guide describes the frontend files and container configuration in this repository. The actual API endpoint, network reachability and application health depend on the selected runtime environment and should be verified there.
