# SNTA-IDS

Smart Network Traffic Analyzer and AI-Based Intrusion Detection System.

This repository contains an enterprise-grade baseline implementation of a Smart Network Traffic Analyzer and AI-Based Intrusion Detection System. It includes the full module set requested in the master prompt: authentication, database models, repositories, packet capture/processing, traffic analytics, rule IDS, ML inference/training, alerts, WebSockets, dashboard, reports, settings, testing, Docker, deployment docs, and architecture docs.

## Implemented Modules

- Project setup with CI, Docker, environment templates, and docs
- JWT authentication, refresh tokens, password hashing, logout, and RBAC
- Async SQLAlchemy models for Users, Packets, Alerts, Predictions, TrafficStatistics, NetworkInterfaces, and SystemSettings
- Alembic migration baseline and repository pattern
- FastAPI controllers, services, middleware, logging, configuration, and exception handling
- Packet capture engine with interface discovery, start/pause/resume/stop, and safe simulated capture for development
- Packet processing with flow IDs, flow duration, bytes per flow, packets per flow, TTL, window size, and metadata
- Traffic analyzer with packets/sec, bandwidth, top IPs, top ports, protocol distribution, timeline, and Redis cache
- Rule IDS for SYN/UDP/ICMP/DNS/HTTP floods, port scans, SSH/FTP brute force, blacklisted IPs, and abnormal packet sizes
- ML IDS service with Random Forest training utility, model persistence, bootstrap anomaly inference, and prediction API
- Alert engine with filtering, search, pagination, read/status updates, CSV export, and notification hook
- WebSocket server broadcasting packets, alerts, traffic, and predictions
- React dashboard with Login, Dashboard, Live Traffic, Packets, Alerts, Statistics, Predictions, Reports, Settings, and 404 pages
- Reports for daily, weekly, and monthly summaries with CSV, Excel-compatible, and PDF exports
- Settings APIs for interfaces, thresholds, backup, and restore
- Pytest/Vitest-ready project layout and smoke tests
- Docker Compose for backend, frontend, worker, PostgreSQL, Redis, plus production Nginx/Prometheus/Grafana overlay
- AWS EC2 deployment guide and documentation set

## Folder Structure

```text
.
|-- backend/
|   |-- api/
|   |-- auth/
|   |-- config/
|   |-- database/
|   |-- intrusion_detection/
|   |-- middleware/
|   |-- ml_engine/
|   |-- models/
|   |-- packet_capture/
|   |-- packet_processing/
|   |-- repositories/
|   |-- schemas/
|   |-- services/
|   |-- traffic_analysis/
|   |-- utils/
|   `-- websocket/
|-- frontend/
|   `-- src/
|       |-- charts/
|       |-- components/
|       |-- context/
|       |-- hooks/
|       |-- layouts/
|       |-- pages/
|       |-- services/
|       `-- websocket/
|-- ml/
|   |-- datasets/
|   |-- notebooks/
|   |-- saved_models/
|   `-- training/
|-- tests/
|   |-- backend/
|   |-- frontend/
|   |-- integration/
|   `-- ml/
|-- docker/
|-- docs/
`-- scripts/
```

## Prerequisites

- Python 3.12
- Node.js 22 or newer
- Docker and Docker Compose
- PostgreSQL 16 and Redis 7 when running services outside Docker
- Administrator/root privileges for packet capture modules in later phases

## How to Run

```bash
cp .env.example .env
docker compose up --build
```

Create the first admin user:

```bash
python scripts/create_admin.py
```

## How to Test

```bash
python --version
npm --version
docker compose config
pytest tests/backend
npm --prefix frontend install
npm --prefix frontend run lint
npm --prefix frontend run build
```

## API Documentation

Swagger/OpenAPI documentation is available at:

- Local Swagger UI: `http://localhost:8000/docs`
- Local OpenAPI JSON: `http://localhost:8000/openapi.json`

## Database Changes

The application includes SQLAlchemy models and an Alembic baseline migration. Local development also creates tables on startup for fast onboarding.

## Security Baseline

- Secrets are excluded from Git through `.gitignore`
- `.env.example` documents required configuration without real credentials
- Docker Compose separates backend, frontend, PostgreSQL, and Redis services
- Authentication uses short-lived access tokens, refresh tokens, hashed passwords, RBAC, CORS, rate limiting, and secure headers

## Common Mistakes

- Committing `.env` or real private keys
- Installing dependencies globally instead of using a virtual environment
- Running packet capture without the privileges required by the operating system
- Running live packet capture without OS-level packet capture privileges
- Training on CICIDS2017 before downloading the dataset into `ml/datasets`

## Interview Questions

- Why use Clean Architecture for a cybersecurity monitoring platform?
- Why should secrets be provided through environment variables?
- What are the tradeoffs of using Docker Compose in local development?
- Why separate packet capture, processing, analysis, and intrusion detection into different modules?
- What risks are introduced by granting packet capture permissions to a container?

## Useful Docs

- [Architecture](docs/architecture.md)
- [API](docs/api.md)
- [User Guide](docs/user-guide.md)
- [Developer Guide](docs/developer-guide.md)
- [Deployment Guide](docs/deployment.md)
- [Contribution Guide](docs/contributing.md)

## Git Commit Message

```text
feat: build enterprise snta ids platform
```
