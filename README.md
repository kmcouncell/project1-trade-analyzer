# Project 1 - Trade Analyzer

Full-stack project with:
- `backend/`: FastAPI + pandas + SQLAlchemy + PostgreSQL integration
- `frontend/`: React + Recharts dashboard
- `.vscode/`: VS Code tasks, launch config, and recommendations
- `docker-compose.yml`: one-command local stack

## Folder Structure

```text
project1-trade-analyzer/
  .vscode/
  backend/
    app/
      api/
      core/
      db/
      models/
      services/
    tests/
  frontend/
    src/
      components/
```

## Option A: Run with Docker (recommended)

1. Install Docker Desktop
2. From project root:
   - `docker compose up --build`
3. Access:
   - Backend docs: `http://localhost:8000/docs`
   - Frontend: `http://localhost:5173`

Stop:
- `docker compose down`

## Option B: Run locally without Docker

### Backend
1. `cd backend`
2. `py -m pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and set a PostgreSQL URL, or keep defaults
4. `py -m uvicorn app.main:app --reload --port 8000`

### Frontend
1. Install Node.js 20+
2. `cd frontend`
3. `npm install`
4. `npm run dev`

## Backend API

- `POST /upload`  
  Multipart form fields:
  - `file` (CSV)
  - `user_email`
  - `user_name`

- `POST /analyze`  
  JSON body:
  - `user_email`

- `GET /analyze/performance?user_email=...`
- `GET /health`

## Tests

From `backend/`:
- `py -m pytest -q`

## VS Code Integration

Open `project1-trade-analyzer` as your workspace folder in VS Code, then use:
- `Run and Debug` -> `FastAPI: Debug Server`
- `Terminal -> Run Task`:
  - `Backend: Install deps`
  - `Backend: Run API`
  - `Backend: Test`
  - `Docker: Up`
  - `Docker: Down`
