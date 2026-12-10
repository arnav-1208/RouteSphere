# API and Data Flow Notes

## Main user journey

1. A dispatcher signs in through `POST /api/v1/auth/login` and receives a short-lived JWT.
2. The frontend sends the JWT as a Bearer token to protected API routes.
3. Express validates the token and scopes SQL reads/writes by the authenticated user's `tenant_id`.
4. A dispatcher creates a shipment; the API validates the resource and inserts it into PostgreSQL.
5. The dispatcher assigns a driver and vehicle. GPS events are sent to the FastAPI tracking service.
6. FastAPI validates coordinates, deduplicates repeated event IDs and derives the latest position from event timestamps.
7. The frontend displays shipment status and estimated arrival. Delivery proof is recorded through the Express API.

## Sequence diagram

```mermaid
sequenceDiagram
 actor Dispatcher
 participant UI as Next.js UI
 participant API as Express API
 participant DB as PostgreSQL
 participant Track as FastAPI Tracking
 Dispatcher->>UI: Create shipment
 UI->>API: POST /shipments + JWT
 API->>API: Validate JWT, role and payload
 API->>DB: Insert tenant-scoped shipment
 DB-->>API: Shipment row
 API-->>UI: 201 Created
 UI->>Track: POST /events
 Track->>Track: Validate + deduplicate GPS event
 Track-->>UI: Accepted / duplicate
```

## API error shape

```json
{"success":false,"message":"A safe user-facing error message"}
```

## GPS service examples

- `POST /events` – validate and accept a GPS event.
- `GET /vehicles/{vehicle_id}/latest` – return latest event by event timestamp.
- `GET /eta?distance_km=120&average_speed_kmh=40` – estimate travel time.
- `POST /routes/optimize` – nearest-neighbour stop sequencing.

The tracking service currently uses in-memory storage for demonstration. Persistent tracking storage and tenant-authenticated service-to-service access are required before production.
