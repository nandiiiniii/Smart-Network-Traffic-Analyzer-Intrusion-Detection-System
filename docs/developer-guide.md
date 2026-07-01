# Developer Guide

Backend code follows API -> Service -> Repository -> Model boundaries.

- Add route handlers in `backend/api`.
- Put business rules in `backend/services`, `backend/intrusion_detection`, or `backend/ml_engine`.
- Keep database access in `backend/repositories`.
- Add request/response contracts in `backend/schemas`.
- Add SQLAlchemy tables in `backend/models` and migrations in `backend/database/migrations`.

Frontend code uses route pages, reusable components, API services, context, hooks, and charts. Keep page-level orchestration in `frontend/src/pages` and reusable UI in `frontend/src/components`.
