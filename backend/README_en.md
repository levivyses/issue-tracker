# IssueTracker

**Full‑stack Issue Tracker** — production‑grade demo project to showcase Full‑Stack skills (FastAPI backend, React frontend).

## Quick pitch
**IssueTracker — Full‑Stack Application (FastAPI + React)**

A production-ready issue tracking system with authentication, role management, real-time updates, notifications and a fully featured React UI. Ideal for portfolio and technical interviews.

## Features
- JWT authentication and user registration
- Role checks (admin / user)
- CRUD for issues with Pydantic validation
- WebSocket notifications for real‑time updates
- SQLite by default (easy to replace with Postgres)
- Dockerfile and docker‑compose for local containers
- Unit tests with pytest
- Simple CI-ready structure

## Tech stack
**Backend:** FastAPI, SQLAlchemy, Pydantic, Uvicorn, python-jose, passlib  
**Frontend:** React, fetch/Axios, WebSocket  
**DevOps:** Docker, docker-compose

## Quick start (Docker)
```bash
git clone https://github.com/levivyses/issue-tracker.git
cd issue-tracker
docker-compose up --build
```

Backend: `http://localhost:8000` (Swagger: `/docs`)  
Frontend: `http://localhost:3000` or port set in compose

## Local developer run (backend)
```bash
cd backend
python -m venv .venv
# Linux / macOS
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

## Environment variables
- `DATABASE_URL` — DB connection string (default `sqlite:///./test.db`)
- `SECRET_KEY` — JWT secret (set for production)
- `PORT` — server port

## API examples
Register:
```bash
curl -X POST "http://localhost:8000/auth/register" -H "Content-Type: application/json" -d '{"username":"alice","password":"secret123"}'
```

Login (get token):
```bash
curl -X POST "http://localhost:8000/auth/token" -d "username=alice&password=secret123" -H "Content-Type: application/x-www-form-urlencoded"
```

Create issue:
```bash
curl -X POST "http://localhost:8000/issues" -H "Authorization: Bearer <TOKEN>" -H "Content-Type: application/json" -d '{"title":"Bug: X","description":"Details"}'
```

## Tests
```bash
cd backend/app
pytest -q
```

---
Use this README for your GitHub repository and paste the Quick pitch into your Upwork portfolio item.
