# Module 1 - Project Setup

## Goal

Create the production-ready foundation for SNTA-IDS without implementing product features. This module establishes the architecture, dependency manifests, container baseline, CI workflow, and smoke-test entry points.

## Folder Structure

```text
backend/                 FastAPI application and backend clean architecture packages
frontend/                React, TypeScript, Vite, Tailwind application shell
ml/                      Dataset, notebook, training, and saved-model workspace
tests/                   Backend, frontend, integration, and ML tests
docker/                  Deployment-specific Docker and Nginx assets in later modules
docs/                    Project and module documentation
scripts/                 Operational and developer scripts in later modules
.github/workflows/      CI pipelines
```

## File-by-File Implementation

| File | Purpose |
| --- | --- |
| `.gitignore` | Excludes Python, Node, runtime, dataset, model, log, and secret artifacts. |
| `.env.example` | Documents required environment variables without storing real secrets. |
| `requirements.txt` | Pins backend, networking, ML, testing, and linting dependencies. |
| `package.json` | Root workspace commands that delegate frontend tasks. |
| `Dockerfile` | Backend image using Python 3.12, packet-capture system packages, and Uvicorn. |
| `docker-compose.yml` | Local orchestration for backend, frontend, PostgreSQL, and Redis. |
| `pyproject.toml` | Ruff and Pytest configuration. |
| `backend/main.py` | FastAPI application factory with an operational health endpoint only. |
| `frontend/package.json` | React 19, Vite, Tailwind, Shadcn-compatible utility dependencies, charts, router, query, and WebSocket client dependencies. |
| `frontend/Dockerfile` | Frontend development container. |
| `frontend/index.html` | Vite HTML entry point. |
| `frontend/src/App.tsx` | Minimal application shell for smoke testing. |
| `frontend/src/main.tsx` | React root bootstrap. |
| `frontend/src/styles.css` | Tailwind CSS entry point and base page defaults. |
| `frontend/vite.config.ts` | Vite React configuration. |
| `frontend/tsconfig*.json` | Strict TypeScript configuration. |
| `frontend/tailwind.config.ts` | Tailwind configuration. |
| `frontend/postcss.config.js` | Tailwind and Autoprefixer PostCSS pipeline. |
| `frontend/eslint.config.js` | TypeScript and React Hooks lint rules. |
| `.github/workflows/ci.yml` | Backend and frontend CI jobs. |
| `tests/backend/test_health.py` | Smoke test for backend health endpoint. |
| `.gitkeep` files | Preserve empty clean architecture directories until feature modules populate them. |

## API Documentation

Module 1 exposes one operational endpoint:

| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/health` | Confirms the backend process is alive. |

When the backend is running, Swagger is available at `/docs` and OpenAPI JSON at `/openapi.json`.

## Database Changes

No database schema is created in Module 1. PostgreSQL is included in Docker Compose so Module 3 can add SQLAlchemy models and Alembic migrations against a stable local service.

## Error Handling and Logging

Centralized exception handling and Loguru configuration begin in Module 4. Module 1 keeps only framework defaults because there are no business workflows yet.

## Security Best Practices

- Real secrets belong in `.env`, which is ignored by Git.
- `.env.example` uses sample credentials only.
- Backend and frontend run as separate services.
- PostgreSQL and Redis are isolated as named Compose services.
- Packet-capture Linux capabilities are declared explicitly for later modules.

## Performance Notes

The scaffold avoids heavy startup work. Performance-critical packet capture, processing, caching, and ML inference paths are introduced in later modules where they can be benchmarked directly.

## How to Run

```bash
cp .env.example .env
docker compose up --build
```

Backend health check:

```bash
curl http://localhost:8000/health
```

Frontend:

```bash
npm --prefix frontend install
npm --prefix frontend run dev
```

## How to Test

```bash
pip install -r requirements.txt
pytest tests/backend
npm --prefix frontend install
npm --prefix frontend run lint
npm --prefix frontend run build
docker compose config
```

## Integration With Module 2

Module 2 should add authentication inside the existing backend boundaries:

- `backend/auth/` for password hashing, JWTs, roles, and auth services
- `backend/api/` for auth routes
- `backend/schemas/` for request and response DTOs
- `backend/models/` and `backend/repositories/` only if user persistence is introduced before Module 3
- `frontend/src/pages/` and `frontend/src/services/` for login and registration screens

## Common Mistakes

- Adding real product features during setup.
- Hard-coding secrets in Docker or source files.
- Mixing packet capture logic into API route files.
- Treating Redis/PostgreSQL as optional when later modules depend on them.
- Forgetting that packet capture requires elevated OS permissions.

## Interview Questions

1. Why is Clean Architecture useful for an IDS platform?
2. Why should packet capture, packet processing, traffic analysis, and alerting be separate modules?
3. What should and should not be committed to source control?
4. What are the security implications of `NET_ADMIN` and `NET_RAW` container capabilities?
5. Why use Docker Compose before introducing cloud deployment?

## Suggested Git Commit Message

```text
chore: scaffold production project structure
```
