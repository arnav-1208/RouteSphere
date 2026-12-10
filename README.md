# RouteSphere

**Fleet, Shipment, Dispatch & Real-Time Delivery Tracking Platform**  
Advanced full-stack logistics engineering project aligned with Project 10 assessment requirements.

## What is included

- Next.js App Router frontend with separate pages for dashboard, shipments, dispatch, live tracking, routes, fleet, drivers, warehouse, delivery proof, maintenance, notifications, analytics, customers, settings, login and registration.
- Express REST API with JWT login, password hashing, validation, tenant-scoped data access, rate limiting, health endpoint and PostgreSQL persistence.
- PostgreSQL schema for tenants, users, customers, vehicles, drivers, shipments, route plans, dispatch assignments, GPS events, warehouse records, delivery proofs, maintenance, notifications and audit logs.
- Authenticated operations assistant API with tenant-scoped shipment/fleet/driver lookup, source references, prompt version metadata and feedback audit events. It uses a deterministic demo provider so the feature works without paid model credentials.
- FastAPI tracking service for GPS event ingestion, duplicate-event idempotency, latest vehicle position, ETA and nearest-neighbour route sequencing.
- Docker Compose stack for frontend, backend, tracking service, PostgreSQL and Redis.
- GitHub Actions build/test workflow and Python API tests.

## Architecture

```mermaid
flowchart LR
  U[Admin / Dispatcher / Driver / Customer] --> FE[Next.js Frontend]
  FE --> API[Express REST API]
  API --> DB[(PostgreSQL)]
  API --> R[(Redis)]
  FE --> PY[FastAPI Tracking & Route Service]
  PY --> API
  API --> AUD[Audit / Operational Events]
```

Express is the owner of core business records and PostgreSQL is the system of record. FastAPI owns the tracking/optimization computation boundary; this starter stores its GPS events in process memory for deterministic local demonstrations. For production, persist tracking events in PostgreSQL/Redis streams and add a durable worker.

## Run with Docker

1. Install Docker Desktop and start its Linux engine.
2. Copy `.env.example` to `.env` and replace the database password and JWT secret.
3. From the project root run:

```bash
docker compose up --build -d
```

4. On Windows PowerShell, you can run `./start.ps1` to build, start, wait for the API and seed demo data automatically. Alternatively, initialize demo data manually:

```bash
docker compose exec backend node dist/db/seed.js
```

The database schema is created automatically by the PostgreSQL init script. The command above creates the demo administrator and sample operational records.

## Development setup

### Backend

```bash
cd backend
npm install
# Set DATABASE_URL and JWT_SECRET in your shell or .env
npm run build
npm test
npm run seed
npm run dev
```

### Backend tests

```bash
cd backend
npm install
npm test
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

### Tracking service

```bash
cd tracking-service
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
pytest -q
```

## URLs

- Frontend: http://localhost:3004
- API health: http://localhost:5004/health
- API base: http://localhost:5004/api/v1
- FastAPI Swagger: http://localhost:8004/docs
- Tracking health: http://localhost:8004/health

## Demo account

- Email: `admin@routesphere.local`
- Password: `RouteSphere@123`

The demo account is created by `npm run seed` after the database is available. Change the password and JWT secret before any shared or public deployment.

## Main API endpoints

- `POST /api/v1/auth/register`
- `POST /api/v1/auth/login`
- `GET /api/v1/shipments`, `POST /api/v1/shipments`
- `GET /api/v1/fleet/vehicles`, `POST /api/v1/fleet/vehicles`
- `GET /api/v1/fleet/drivers`, `POST /api/v1/fleet/drivers`
- `GET /api/v1/dispatch`, `POST /api/v1/dispatch`
- `GET /api/v1/tracking/events`, `POST /api/v1/tracking/events`
- `GET /api/v1/analytics/overview`

Authenticated endpoints require `Authorization: Bearer <token>`.

## Important limitations to complete before production

- GPS events in the FastAPI demonstration are in-memory and reset when the service restarts; connect the tracking service to durable event storage for production.
- The map panel is a clearly labelled illustrative network view, not a live map provider integration. Configure an approved map/geocoding provider and secure its key server-side.
- Route sequencing uses a nearest-neighbour heuristic; it is not guaranteed globally optimal and does not yet solve vehicle-routing/time-window constraints.
- Redis is provisioned but background workers/queues are an extension point. Configure BullMQ or an equivalent worker before relying on asynchronous notifications.
- Add full role-specific UI guards, fine-grained resource authorization, refresh-token revocation, upload storage for proof-of-delivery, webhook verification, monitoring, backups, HTTPS and production secret management before production use.
- The operations assistant currently uses deterministic database lookups, not an LLM. A hosted/local model adapter, prompt evaluation suite, embeddings/vector retrieval and stateful agent workflow still need to be added for full AI/agentic assessment completion.

## Assessment evidence

The repository includes a service architecture diagram, PostgreSQL schema, FastAPI OpenAPI documentation, test examples and a CI workflow. Add screenshots, a Postman collection, ER/DFD diagrams, deployment evidence and a recorded walkthrough after running and validating the stack.

## Shipment lifecycle

The Express API includes `PATCH /api/v1/shipments/:id/status` with a server-enforced status transition graph and a tenant-scoped row lock. Status changes are written to the audit log. The Shipments page exposes this status selector. Fleet administrators and dispatchers can update shipment status subject to the API role check. Driver-specific assigned-shipment updates need a user-to-driver assignment relation and are not enabled yet.
