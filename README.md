# Bismarck Field Service

Field service operations prototype with three parts:

- `fieldservice/backend`: FastAPI backend for customers, sites, technicians, visits, and scheduling
- `fieldservice/frontend-dispatch`: dispatch-facing React/Vite frontend
- `fieldservice/pwa-tech`: technician-facing React/Vite PWA

## Stack

- FastAPI
- SQLAlchemy
- Alembic
- PostgreSQL/PostGIS
- Redis
- OR-Tools
- React
- TypeScript
- Vite
- Docker Compose

## Local Run

From `fieldservice/`:

```bash
make run
```

This starts:

- backend on `http://localhost:8000`
- dispatch frontend on `http://localhost:5173`
- technician PWA on `http://localhost:5174`

## Services

- `db`: Postgres/PostGIS
- `redis`: cache / queue support
- `backend`: FastAPI API
- `frontend-dispatch`: dispatch UI
- `pwa-tech`: technician UI
- `osrm`: routing service

## Notes

- `.env.example` contains local development defaults
- this repository is a working prototype and not a hardened production deployment
