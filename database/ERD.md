# RouteSphere Database ERD

```mermaid
erDiagram
 TENANTS ||--o{ USERS : contains
 TENANTS ||--o{ CUSTOMERS : owns
 TENANTS ||--o{ VEHICLES : owns
 TENANTS ||--o{ DRIVERS : employs
 TENANTS ||--o{ SHIPMENTS : manages
 TENANTS ||--o{ ROUTE_PLANS : plans
 TENANTS ||--o{ GPS_EVENTS : records
 TENANTS ||--o{ DISPATCH_ASSIGNMENTS : schedules
 TENANTS ||--o{ DELIVERY_PROOFS : verifies
 TENANTS ||--o{ MAINTENANCE_RECORDS : tracks
 CUSTOMERS ||--o{ SHIPMENTS : books
 USERS ||--o| DRIVERS : profile
 SHIPMENTS ||--o{ DELIVERY_PROOFS : confirmed_by
 TENANTS ||--o{ NOTIFICATIONS : receives
 TENANTS ||--o{ AUDIT_LOGS : audits
```

All operational records carry `tenant_id` to support tenant partitioning. Shipment tracking numbers and vehicle registration numbers are unique within a tenant. GPS coordinates have range constraints and GPS event idempotency keys are unique per tenant.
