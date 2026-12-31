# CloudStack Usage PoC

Small local FastAPI + React dashboard for CloudStack VM and domain usage.

## Configure

Create `.env` (or `backend/.env`) from the example:

```bash
cp .env.example .env
```

Fill in `CLOUDSTACK_API_KEY` and `CLOUDSTACK_SECRET_KEY`.

## Run with Docker

```bash
docker compose up --build
```

Open http://localhost:3000.

## Run without Docker

Backend:

```bash
cd backend
uv sync
uv run uvicorn app.main:app --reload --port 8000
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:3000.
