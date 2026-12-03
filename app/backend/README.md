# Expense Tracker Backend

The backend is the Node.js and Express API for the Expense Tracker application. It provides the application routes, connects to MongoDB through Mongoose, exposes health and readiness endpoints, and publishes Prometheus metrics.

## Technology

- Node.js with ES modules
- Express 4
- MongoDB with Mongoose
- JWT and bcrypt-related application dependencies
- Helmet, CORS and Morgan middleware
- Prometheus client instrumentation
- Jest and Supertest for endpoint tests

## Project structure

| Path | Responsibility |
|---|---|
| `app.js` | Creates the Express application, configures middleware and routes, and exposes metrics and health endpoints |
| `server.js` | Starts the HTTP server and retries the MongoDB connection until it succeeds |
| `DB/Database.js` | Establishes the Mongoose connection using `MONGO_URL` |
| `Routers/` | Transaction and user route definitions |
| `controllers/` | Request-handling logic |
| `models/` | Mongoose data models |
| `config/config.env.example` | Example runtime environment variables |
| `monitoring/metrics.js` | Prometheus registry, default metrics, HTTP counter and duration histogram |
| `tests/` | Health and readiness endpoint tests |

## Runtime configuration

The example configuration file is `config/config.env.example`:

```dotenv
PORT=3000
MONGO_URL=mongodb://mongodb:27017/expense-tracker
JWT_SECRET=your-secret-here
```

Supply environment-specific values through the chosen local or deployment environment. The example file is a template, not a populated production configuration. Replace the JWT placeholder with a strong secret in the runtime environment; never commit real credentials or tokens.

The application reads `PORT` and `MONGO_URL` from the process environment. The database connection is established by `server.js` through `connectDB()`.

## Local development

From `app/backend/`, install the dependencies:

```bash
npm ci
```

Provide the required environment variables in your local shell or your selected environment-management workflow, then start the server:

```bash
npm start
```

The development script is:

```bash
npm run dev
```

The scripts currently defined in `package.json` are:

| Command | Purpose |
|---|---|
| `npm start` | Starts `server.js` |
| `npm run dev` | Starts the server with Nodemon and sets `APP_ENV=local` |
| `npm run validate` | Runs Node syntax checking on `app.js` |
| `npm test` | Runs the Jest test suite with Node's experimental VM modules option |

## HTTP endpoints

| Endpoint | Purpose |
|---|---|
| `GET /` | Returns a basic service response |
| `GET /health` | Reports HTTP process health |
| `GET /ready` | Reports readiness based on the Mongoose connection state |
| `GET /metrics` | Exposes Prometheus metrics |
| `/api/v1` | Mount point for transaction routes |
| `/api/auth` | Mount point for user routes |

The health and readiness endpoints represent different checks:

- `/health` returns HTTP 200 with status `UP` when the Express handler responds.
- `/ready` returns HTTP 200 when Mongoose reports a connected database; otherwise it returns HTTP 503.

The backend starts its HTTP listener independently of MongoDB and retries the database connection every five seconds until it succeeds. Therefore, an HTTP health response alone does not establish database readiness.

## Monitoring

The `/metrics` endpoint exposes the Prometheus registry configured in `monitoring/metrics.js`. The application records:

- Total HTTP requests, labelled by method, route and status code.
- HTTP request duration, labelled by method and route.
- Default process/runtime metrics collected by the Prometheus client.

See the repository's [monitoring guide](../../monitoring/README.md) for the wider Prometheus and Grafana configuration.

## Tests

Run the backend test suite from this directory:

```bash
npm test
```

The checked-in tests cover:
- The `GET /health` response.
- The `GET /ready` response when the database is disconnected.

These tests document the current endpoint checks; they should not be interpreted as comprehensive application, integration or security test coverage.

## Container deployment

The backend image definition is maintained at `docker/backend/Dockerfile`. It uses Node.js 22 slim, installs production dependencies, copies the application and starts it with `npm start`.

The backend listens on port `3000` by default. In the containerized application, provide the MongoDB connection string and other required runtime values through the deployment environment. Do not bake populated secrets into the image.

## Related project documentation

- [Root project overview](../../README.md)
- [Frontend guide](../frontend/README.md)
- [Frontend and full-stack integration — Volume 5](../../docs/Volume-5-Frontend-and-Full-Stack-Integration/README.md)
- [Production-like DevOps pipeline — Volume 9](../../docs/Volume-9-Production-Like-DevOps-Pipeline/README.md)
- [Monitoring and observability configuration](../../monitoring/README.md)

## Operational boundary

This guide describes the backend implementation and the tests present in the repository. Actual database connectivity, route behaviour, metrics scraping and service availability depend on the runtime environment and must be verified there.
