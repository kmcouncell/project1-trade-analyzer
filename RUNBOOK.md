# Trade Analyzer Runbook

This runbook is a copy-paste command guide for running and managing the project locally in VS Code on Windows PowerShell.

---

## 0) Project Paths and Rules

- Project root folder:
  - `C:\Users\counc\AI_ML_Projects\project1-trade-analyzer`
- Backend folder:
  - `C:\Users\counc\AI_ML_Projects\project1-trade-analyzer\backend`
- Frontend folder:
  - `C:\Users\counc\AI_ML_Projects\project1-trade-analyzer\frontend`

Important:
- Commands must be run from the correct folder.
- Backend and frontend run in separate terminals.
- Keep both terminals open while using the app.

---

## 1) One-Time Setup Commands

Run these once after cloning/downloading the project.

### 1.1 Open project root in terminal
```powershell
cd C:\Users\counc\AI_ML_Projects\project1-trade-analyzer
```
What it does:
- Moves your terminal to the project root so relative paths work.

### 1.2 Install backend Python dependencies
```powershell
cd .\backend
py -m pip install -r requirements.txt
```
What it does:
- Installs all backend packages listed in `backend/requirements.txt`.
- Includes FastAPI, pandas, SQLAlchemy, pytest, etc.

### 1.3 Install frontend Node dependencies
```powershell
cd ..\frontend
npm install
```
What it does:
- Installs frontend packages from `frontend/package.json`.
- Creates `node_modules/`.

---

## 2) Daily Start Commands (Run the App)

You need 2 terminals in VS Code.

## Terminal A - Backend
From project root:
```powershell
cd .\backend
py -m uvicorn app.main:app --reload --port 8000
```
What it does:
- Starts FastAPI backend server on port `8000`.
- `--reload` auto-restarts server when backend files change.

Expected URL:
- Backend API docs: `http://127.0.0.1:8000/docs`

## Terminal B - Frontend
From project root:
```powershell
cd .\frontend
npm run dev
```
What it does:
- Starts Vite React development server.

Expected URL:
- Frontend app: `http://localhost:5173`

---

## 3) Commands to Stop Services

In each running terminal:
```powershell
Ctrl + C
```
What it does:
- Stops that server process.

---

## 4) Test Commands

### 4.1 Run backend tests
```powershell
cd C:\Users\counc\AI_ML_Projects\project1-trade-analyzer\backend
py -m pytest -q
```
What it does:
- Runs unit tests in `backend/tests`.
- `-q` means quieter output.

### 4.2 Run tests with full output
```powershell
cd C:\Users\counc\AI_ML_Projects\project1-trade-analyzer\backend
py -m pytest
```
What it does:
- Same tests, but with full detail/warnings.

---

## 5) Useful Validation Commands

### 5.1 Check Python version
```powershell
py --version
```
What it does:
- Confirms Python is installed and available.

### 5.2 Check Node version
```powershell
node -v
```
What it does:
- Confirms Node.js is installed.

### 5.3 Check npm version
```powershell
npm -v
```
What it does:
- Confirms npm is installed.

---

## 6) CSV Upload Format

Required CSV columns:
- `buy_price`
- `sell_price`
- `quantity`

Optional:
- `symbol`
- `trade_date`

Minimal valid example:
```csv
buy_price,sell_price,quantity
100,120,2
50,45,3
20,30,5
```

Rules:
- File extension must be `.csv`.
- Must be UTF-8 text.
- Required numeric columns must be numeric.
- Must have at least one data row.

---

## 7) Common Troubleshooting Commands

### 7.1 Error: `docker` not recognized
Cause:
- Docker not installed/in PATH.
Action:
- Use local backend/frontend commands in this runbook.

### 7.2 Error: `npm` not recognized
Cause:
- Node.js not installed or terminal not restarted after install.
Action:
1. Install Node LTS from `https://nodejs.org`.
2. Close VS Code completely.
3. Reopen VS Code and terminal.
4. Run:
```powershell
node -v
npm -v
```

### 7.3 Backend error: `could not translate host name "db"`
Cause:
- `.env` points to Docker postgres hostname (`db`) while running locally.
Action:
- Ensure `backend/.env` has:
```env
DATABASE_URL=sqlite:///./app.db
```

### 7.4 Backend startup SQLite index error
Cause:
- Old local SQLite file from previous schema state.
Action:
```powershell
cd C:\Users\counc\AI_ML_Projects\project1-trade-analyzer\backend
del app.db
py -m uvicorn app.main:app --reload --port 8000
```
What it does:
- Deletes old local DB file and rebuilds tables on startup.

### 7.5 Frontend dependency issues
Action:
```powershell
cd C:\Users\counc\AI_ML_Projects\project1-trade-analyzer\frontend
rmdir /s /q node_modules
del package-lock.json
npm install
npm run dev
```
What it does:
- Clears and reinstalls frontend dependencies from scratch.

---

## 8) Quick Command Block (Copy/Paste)

Use this when starting fresh each day.

Backend terminal:
```powershell
cd C:\Users\counc\AI_ML_Projects\project1-trade-analyzer\backend
py -m uvicorn app.main:app --reload --port 8000
```

Frontend terminal:
```powershell
cd C:\Users\counc\AI_ML_Projects\project1-trade-analyzer\frontend
npm run dev
```

---

## 9) URLs You Use Most

- Backend docs: `http://127.0.0.1:8000/docs`
- Backend health: `http://127.0.0.1:8000/health`
- Frontend app: `http://localhost:5173`

---

## 10) VS Code UI Alternative (No Manual Typing)

You can run saved commands from VS Code tasks:

1. Click `Terminal` -> `Run Task...`
2. Select:
   - `Backend: Install deps`
   - `Backend: Run API`
   - `Backend: Test`
   - `Docker: Up` (only if Docker installed)

---

## 11) Safe Workflow Order

1. Start backend.
2. Start frontend.
3. Open frontend URL.
4. Upload CSV.
5. Verify chart + total profit.
6. Test `/analyze` in backend docs.
7. Run backend tests before ending work.

