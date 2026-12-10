# RouteSphere
## Multi-Tenant Logistics, Fleet & Shipment Management Platform

RouteSphere is a full-stack logistics management platform designed to streamline shipment operations, fleet management, driver coordination, dispatch planning, warehouse activities, and delivery tracking through a centralized web application.

---

## Table of Contents

1. Project Overview
2. Objectives
3. Key Features
4. Technology Stack
5. System Architecture
6. Entity Relationship Diagram (ERD)
7. Data Flow Diagram (DFD)
8. Database Design
9. Project Structure
10. Installation and Setup
11. Environment Configuration
12. Docker Services
13. Demo Login
14. API Documentation
15. Testing
16. Security
17. Future Enhancements
18. Author

---

## 1. Project Overview

Logistics organizations handle multiple interconnected operations, including shipment registration, customer management, vehicle allocation, driver assignment, dispatch planning, warehouse handling, and delivery confirmation.

RouteSphere provides a centralized application to manage these operations and maintain logistics-related information.

The platform uses a multi-tenant-oriented architecture with a Next.js frontend, Node.js backend, PostgreSQL database, Redis infrastructure, and a dedicated Python tracking service.

## 2. Project Objectives

- Centralize shipment and logistics operations.
- Improve vehicle and driver management.
- Simplify dispatch and delivery coordination.
- Maintain customer and warehouse records.
- Provide tracking-related API functionality.
- Support operational monitoring.
- Build a modular and scalable application architecture.

## 3. Key Features

| Module | Functionality |
|---|---|
| Dashboard | Operational overview |
| Shipments | Shipment creation and status records |
| Customers | Customer information management |
| Fleet | Vehicle registration and availability |
| Drivers | Driver information and availability |
| Dispatch | Driver and vehicle assignment |
| Tracking | Shipment tracking and GPS event handling |
| Routes | Route planning records |
| Warehouse | Warehouse and handling records |
| Deliveries | Delivery and proof records |
| Maintenance | Vehicle maintenance records |
| Notifications | Operational notifications |
| Analytics | Operational information overview |
| AI Assistant | Demonstration logistics assistant |

Note: GPS updates in the demonstration environment may use simulated data. The current assistant uses a deterministic demonstration provider rather than a hosted LLM.

---

## 4. Technology Stack

| Layer | Technology |
|---|---|
| Frontend | Next.js, React, TypeScript |
| Backend | Node.js, Express.js, TypeScript |
| Tracking Service | Python, FastAPI |
| Database | PostgreSQL |
| Cache Infrastructure | Redis |
| Authentication | JWT |
| Containerization | Docker, Docker Compose |
| Backend Testing | Jest |
| Tracking Testing | Pytest |
| API Testing | Postman |
| CI | GitHub Actions |

---

## 5. System Architecture

RouteSphere follows a service-oriented application structure.

```mermaid
flowchart TB
    U[Users / Administrators / Operators]
    F[Next.js Frontend]
    API[Express Backend API]
    DB[(PostgreSQL Database)]
    R[(Redis)]
    T[Python FastAPI Tracking Service]

    U --> F
    F --> API
    API --> DB
    API --> R
    API --> T
    T --> DB
```

### Architecture Components

- **Frontend:** Provides application pages and user interaction.
- **Backend API:** Handles authentication, application routes, and business operations.
- **PostgreSQL:** Stores tenant, user, shipment, fleet, and operational records.
- **Redis:** Provides cache and queue infrastructure.
- **Tracking Service:** Handles tracking-related API functionality.
- **Docker Compose:** Coordinates local application services.

---

## 6. Entity Relationship Diagram (ERD)

The following logical ER diagram represents the major data entities used by RouteSphere and their conceptual relationships.

```mermaid
erDiagram
    TENANTS ||--o{ USERS : contains
    TENANTS ||--o{ CUSTOMERS : manages
    TENANTS ||--o{ VEHICLES : owns
    TENANTS ||--o{ DRIVERS : manages
    TENANTS ||--o{ SHIPMENTS : manages
    TENANTS ||--o{ ROUTE_PLANS : creates
    TENANTS ||--o{ NOTIFICATIONS : receives
    TENANTS ||--o{ DISPATCH_ASSIGNMENTS : manages
    TENANTS ||--o{ GPS_EVENTS : records
    TENANTS ||--o{ WAREHOUSE_RECORDS : maintains
    TENANTS ||--o{ DELIVERY_PROOFS : stores
    TENANTS ||--o{ MAINTENANCE_RECORDS : tracks

    SHIPMENTS ||--o{ DISPATCH_ASSIGNMENTS : assigned_to
    SHIPMENTS ||--o{ GPS_EVENTS : tracked_by
    SHIPMENTS ||--o{ WAREHOUSE_RECORDS : handled_in
    SHIPMENTS ||--o{ DELIVERY_PROOFS : confirmed_by

    VEHICLES ||--o{ MAINTENANCE_RECORDS : receives

    TENANTS {
        uuid id PK
        varchar name
        varchar slug
    }

    USERS {
        uuid id PK
        uuid tenant_id FK
        varchar name
        varchar email
        varchar password_hash
        varchar role
    }

    CUSTOMERS {
        uuid id PK
        uuid tenant_id FK
        varchar company_name
        varchar contact_name
        varchar email
        varchar phone
    }

    VEHICLES {
        uuid id PK
        uuid tenant_id FK
        varchar registration_number
        varchar vehicle_type
        numeric capacity_kg
        varchar current_status
    }

    DRIVERS {
        uuid id PK
        uuid tenant_id FK
        varchar name
        varchar phone
        varchar licence_number
        varchar availability_status
    }

    SHIPMENTS {
        uuid id PK
        uuid tenant_id FK
        varchar tracking_number
        varchar customer_name
        text origin
        text destination
        numeric weight_kg
        varchar status
    }

    ROUTE_PLANS {
        uuid id PK
        uuid tenant_id FK
        varchar route_name
        text origin
        text destination
        numeric distance_km
        integer estimated_minutes
        varchar status
    }

    DISPATCH_ASSIGNMENTS {
        uuid id PK
        uuid tenant_id FK
        varchar shipment_id
        varchar driver_name
        varchar vehicle_number
        varchar status
    }

    GPS_EVENTS {
        uuid id PK
        uuid tenant_id FK
        varchar shipment_id
        varchar vehicle_id
        numeric latitude
        numeric longitude
        varchar event_type
    }

    WAREHOUSE_RECORDS {
        uuid id PK
        uuid tenant_id FK
        varchar warehouse_name
        varchar location
        varchar shipment_id
        varchar handling_status
    }

    DELIVERY_PROOFS {
        uuid id PK
        uuid tenant_id FK
        varchar shipment_id
        varchar recipient_name
        varchar proof_type
        varchar verification_status
    }

    MAINTENANCE_RECORDS {
        uuid id PK
        uuid tenant_id FK
        varchar vehicle_number
        varchar maintenance_type
        date scheduled_date
        varchar status
        numeric cost
    }

    NOTIFICATIONS {
        uuid id PK
        uuid tenant_id FK
        varchar title
        text message
    }
```

**ERD Explanation**

- TENANTS represents the organization or logistics workspace.
- USERS stores user and administrator account information.
- CUSTOMERS stores customer and company details.
- VEHICLES maintains fleet registration and capacity information.
- DRIVERS maintains driver information and availability.
- SHIPMENTS stores shipment and delivery-related information.
- ROUTE_PLANS stores route planning details.
- DISPATCH_ASSIGNMENTS records shipment dispatch assignments.
- GPS_EVENTS stores tracking-related events and coordinates.
- WAREHOUSE_RECORDS maintains warehouse handling information.
- DELIVERY_PROOFS stores delivery verification records.
- MAINTENANCE_RECORDS maintains vehicle service information.
- NOTIFICATIONS stores workspace notifications.

*The diagram is a logical representation. Verify exact primary keys, foreign keys, and column types against `database/init.sql` before treating it as the final physical database schema.*

---

## 7. Data Flow Diagram (DFD)

### 7.1 DFD Level 0 – Context Diagram

This diagram represents RouteSphere as a single system and illustrates how external users and services exchange information with it.

```mermaid
flowchart LR
    A[Administrator]
    D[Dispatcher]
    DR[Driver]
    C[Customer]
    W[Warehouse Operator]

    S((RouteSphere System))

    A -->|User and fleet management data| S
    D -->|Shipment and dispatch information| S
    DR -->|Delivery and tracking updates| S
    C -->|Shipment tracking request| S
    W -->|Warehouse handling updates| S

    S -->|Operational reports| A
    S -->|Dispatch information| D
    S -->|Assigned delivery information| DR
    S -->|Shipment status| C
    S -->|Shipment handling details| W
```

### 7.2 DFD Level 1 – Detailed Data Flow

This diagram breaks the system into its major processes and data stores.

```mermaid
flowchart TB
    U[Users]
    P1((1.0 Authentication))
    P2((2.0 Shipment Management))
    P3((3.0 Fleet and Driver Management))
    P4((4.0 Dispatch Management))
    P5((5.0 Tracking and Delivery))
    P6((6.0 Warehouse Management))
    P7((7.0 Reporting and Notifications))

    D1[(D1 User and Tenant Data)]
    D2[(D2 Shipment Data)]
    D3[(D3 Fleet and Driver Data)]
    D4[(D4 Dispatch Data)]
    D5[(D5 GPS and Delivery Data)]
    D6[(D6 Warehouse Data)]
    D7[(D7 Notification Data)]

    U -->|Login credentials| P1
    P1 <--> D1

    U -->|Shipment details| P2
    P2 <--> D2

    U -->|Vehicle and driver details| P3
    P3 <--> D3

    D2 -->|Shipment information| P4
    D3 -->|Vehicle and driver availability| P4
    P4 <--> D4

    D4 -->|Assigned shipment| P5
    P5 <--> D5
    P5 -->|Delivery status| D2

    D2 -->|Shipment handling request| P6
    P6 <--> D6

    D2 --> P7
    D3 --> P7
    D4 --> P7
    D5 --> P7
    P7 --> D7
    P7 -->|Operational information| U
```

### 7.3 DFD Process Description

| Process | Description |
|---|---|
| 1.0 Authentication | Validates user credentials and manages authentication |
| 2.0 Shipment Management | Manages shipment records and status |
| 3.0 Fleet and Driver Management | Maintains vehicle and driver information |
| 4.0 Dispatch Management | Coordinates shipment, driver, and vehicle assignments |
| 5.0 Tracking and Delivery | Handles tracking events and delivery information |
| 6.0 Warehouse Management | Maintains warehouse handling records |
| 7.0 Reporting and Notifications | Provides operational information and notifications |

---

## 8. Database Design

RouteSphere uses PostgreSQL for persistent data storage.

Major database entities include:

- tenants
- users
- customers
- vehicles
- drivers
- shipments
- route_plans
- dispatch_assignments
- gps_events
- warehouse_records
- delivery_proofs
- maintenance_records
- notifications

The database initialization script is available at:

`database/init.sql`

The logical entity relationship documentation is available at:

`database/ERD.md`

---

## 9. Project Structure

```text
RouteSphere/
├── .github/
│   └── workflows/
│       └── ci.yml
├── backend/
│   ├── src/
│   │   ├── db/
│   │   ├── middleware/
│   │   ├── routes/
│   │   ├── services/
│   │   └── server.ts
│   ├── tests/
│   ├── Dockerfile
│   └── package.json
├── database/
│   ├── init.sql
│   └── ERD.md
├── frontend/
│   ├── app/
│   ├── components/
│   ├── lib/
│   └── Dockerfile
├── tracking-service/
│   ├── app/
│   ├── test_main.py
│   ├── requirements.txt
│   └── Dockerfile
├── tests/
├── .env.example
├── .gitignore
├── docker-compose.yml
├── docs.md
├── postman_collection.json
├── README.md
└── start.ps1
```

---

## 10. Installation and Setup

### Prerequisites

- Git
- Docker Desktop
- Docker Compose
- Modern web browser

### Step 1: Clone Repository

```bash
git clone https://github.com/arnav-1208/RouteSphere.git
cd RouteSphere
```

### Step 2: Create Environment File

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Update the environment values for your local setup.

### Step 3: Build and Start Services

```powershell
docker compose up --build -d
```

### Step 4: Verify Containers

```powershell
docker compose ps
```

### Step 5: Initialize Demonstration Data

```powershell
docker compose exec backend npm run seed
```

---

## 11. Environment Configuration

The `.env.example` file contains configuration placeholders.

| Variable | Description |
|---|---|
| POSTGRES_USER | PostgreSQL username |
| POSTGRES_PASSWORD | Database password |
| POSTGRES_DB | Database name |
| JWT_SECRET | JWT signing secret |
| NEXT_PUBLIC_API_URL | Frontend API endpoint |

Never commit actual environment credentials to the public repository.

---

## 12. Docker Services

Current local development configuration:

| Service | Address |
|---|---|
| Frontend | http://localhost:3004 |
| Backend | http://localhost:5004 |
| Tracking Service | http://localhost:8004/docs |
| PostgreSQL | localhost:5435 |
| Redis | localhost:6381 |

### Health Check

```text
http://localhost:5004/health
```

### Stop Services

```powershell
docker compose down
```

To remove database volumes and stored data intentionally:

```powershell
docker compose down -v
```

---

## 13. Demo Login

The seed script creates a local demonstration administrator account.

| Field | Value |
|---|---|
| Email | admin@routesphere.local |
| Password | RouteSphere@123 |

Login:

http://localhost:3004/login

These credentials are for local demonstration only. Change them before any public deployment.

---

## 14. API Documentation

The Postman collection is available in:

`postman_collection.json`

Import the collection into Postman to inspect and test the available requests.

Backend health endpoint:

```http
GET /health
```

Tracking service documentation:

http://localhost:8004/docs

---

## 15. Testing

### Backend Tests

```powershell
docker compose exec backend npm test
```

### Tracking Service Tests

```powershell
cd tracking-service
pip install -r requirements.txt
pytest
```

### Docker Status

```powershell
docker compose ps
```

---

## 16. Security

- JWT-based authentication.
- Tenant-oriented application architecture.
- Environment-based configuration.
- Private credentials excluded through `.gitignore`.
- Database access through backend services.

Production deployment should additionally use HTTPS, secure secrets, appropriate access controls, and production-grade authorization policies.

---

## 17. Future Enhancements

- Live GPS hardware integration.
- Real-time shipment location updates.
- Advanced route optimization.
- Hosted AI model integration.
- Automated customer notifications.
- Advanced analytics dashboards.
- Expanded integration and end-to-end testing.
- Production cloud deployment.

---

## 18. Author

**Project Name:** RouteSphere  
**Developer:** Arnav  
**GitHub:** https://github.com/arnav-1208

**Repository:** https://github.com/arnav-1208/RouteSphere

### License

Developed as an educational full-stack software engineering project. A formal open-source license can be added when distribution terms are selected.
