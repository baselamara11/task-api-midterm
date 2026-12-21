# Task API — DevOps Midterm 2.0 "From Code to Green CI"

[![CI](https://github.com/baselamara11/task-api-midterm/actions/workflows/ci.yml/badge.svg)](https://github.com/baselamara11/task-api-midterm/actions/workflows/ci.yml)

A small FastAPI + SQLAlchemy task-management API (course starter), wrapped with API tests, Ruff, a
Dockerfile, a GitHub Actions CI pipeline and a Docker Compose setup with PostgreSQL and a named volume.

| Path | What it is |
|---|---|
| `app/` | The API (unchanged starter business logic) |
| `tests/` | `test_smoke.py` (starter) + `test_tasks_api.py` (14 contract tests) |
| `Dockerfile`, `.dockerignore` | Container image for the API |
| `compose.yaml`, `.env.example` | API + PostgreSQL with a named volume |
| `.github/workflows/ci.yml` | CI: ruff → pytest → docker build |
| `docs/API_SPEC.md` | API contract |
| `docs/ENGINEERING_DECISIONS.md` | Why each piece is built the way it is |
| `evidence/` | `MIDTERM_EVIDENCE.md` (E1–E6), `logs/` (raw terminal output), `screenshots/` |
| `AI_USAGE.md` | What AI helped with and how it was verified |

## Prerequisites

- **Git** and a **GitHub** account (collaborator on this repository)
- **Python 3.11+** (CI uses 3.12)
- **Docker** with the Compose plugin (`docker compose version`); Docker Desktop on Windows/macOS
- A shell: Ubuntu on WSL2 / Linux / macOS (commands below). Windows PowerShell equivalents are noted.

## 1. Clone

```bash
git clone https://github.com/baselamara11/task-api-midterm.git
cd task-api-midterm
```

## 2. Run locally (SQLite, no Docker)

```bash
python3 -m venv .venv
source .venv/bin/activate              # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python -m uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs and http://127.0.0.1:8000/health (`{"status":"ok"}`).
The first run creates `data/tasks.db` (git-ignored). Stop with `Ctrl+C`.
Optional sample data (second terminal, venv active): `python -m app.seed`.

API examples (server running; on PowerShell use `curl.exe`):

```bash
curl -i http://127.0.0.1:8000/tasks
curl -i -X POST http://127.0.0.1:8000/tasks -H 'Content-Type: application/json' -d '{"title":"Review PR"}'
curl -i -X PATCH http://127.0.0.1:8000/tasks/1 -H 'Content-Type: application/json' -d '{"status":"done"}'
curl -i -X DELETE http://127.0.0.1:8000/tasks/1
```

## 3. Tests and lint

```bash
python -m pytest -v        # 16 tests: 2 smoke + 14 API contract tests
python -m ruff check .     # "All checks passed!"
```

Tests use an isolated in-memory SQLite database (`tests/conftest.py`), so they never touch
`data/tasks.db` and need no running server or Docker.

## 4. Docker build and run

```bash
docker build -t task-api:local .
docker run -d --name task-api -p 8000:8000 task-api:local
curl -i http://127.0.0.1:8000/health    # HTTP/1.1 200 OK
docker logs task-api
docker rm -f task-api
```

Without `DATABASE_URL` the container uses SQLite inside the container (data is lost with the container).

## 5. Docker Compose: API + PostgreSQL (persistent)

```bash
cp .env.example .env          # PowerShell: Copy-Item .env.example .env
# edit .env and set a real POSTGRES_PASSWORD (.env is git-ignored, never commit it)

docker compose up -d --build --wait   # returns once db and api are both healthy, fails if api exits
docker compose ps             # db and api must both show "(healthy)"
```

Persistence check (the volume `pgdata` keeps the data):

```bash
curl -i -X POST http://127.0.0.1:8000/tasks -H 'Content-Type: application/json' -d '{"title":"Persist me"}'
curl -i http://127.0.0.1:8000/tasks     # task is there
docker compose down                     # NO -v !
docker compose up -d
curl -i http://127.0.0.1:8000/tasks     # task is still there
```

- Stop without losing data: `docker compose down`
- **Delete all data** (removes the volume): `docker compose down -v`. Never do this for the persistence check.
- Inside Compose the API reaches PostgreSQL at host **`db`** (the service name), not `localhost`.
- `/health` only proves the API process is alive. It does **not** test the database. Use `GET /tasks`.

## 6. CI

`.github/workflows/ci.yml` runs on every pull request to `main` and every push to `main`:
checkout → Python 3.12 → `pip install -r requirements-dev.txt` → `ruff check .` → `pytest -v` →
`docker build`. When that job is green, a second job, `container-smoke`, starts the real Compose stack
(API + PostgreSQL), checks `/health`, `POST` and `GET /tasks`, and checks that the task is still there
after `docker compose down` / `up`. So a container that builds but cannot start, or cannot reach the
database, makes CI red. Results are in the **Actions** tab and on each PR. CI does not run on a branch
until a PR to `main` is open.

## 7. Team workflow

Branch → commit → push → PR to `main` → partner reviews (comment) → green CI → **partner** approves
and merges. Nobody approves or merges their own PR. No force-push. Failure experiments (F1, F2)
live on `experiment/*` branches as Draft PRs and are never merged.

Branch protection on `main` enforces this: a PR needs 1 approval from the other student and green
`build-and-test` + `container-smoke`, and the rule applies to admins too.

## Troubleshooting

| Symptom | Cause / fix |
|---|---|
| `ModuleNotFoundError` | Activate the venv, `pip install -r requirements-dev.txt`, run from the repo root |
| Port 8000 already in use | Stop the other server/container (`docker ps`, `docker compose down`) or use `--port 8001` / `-p 8001:8000` |
| Container exits immediately (`Exited (3)`) | `docker logs <name>`: e.g. `Could not import module "app.mainx"` means a wrong module in `CMD` (F3) |
| Container runs but browser can't connect | uvicorn must listen on `0.0.0.0` and the `-p` port must match the `CMD` port |
| `docker build` fails: `Could not open requirements file` | `RUN pip install` runs before `COPY requirements.txt .` (F2). Copy first, then install |
| Compose: `up --wait` fails with `api-1 exited (3)`, logs show `Connection refused` to `127.0.0.1:5432` | `DATABASE_URL` host must be `db`, not `localhost` (F4) |
| `required variable POSTGRES_USER is missing` | Create `.env` from `.env.example` |
| API log: `password authentication failed` | `.env` credentials were changed after the volume was created. PostgreSQL keeps the user/password from the first start. Restore the old values (or, only if the data may be lost, `docker compose down -v`) |
| `db` never becomes healthy | `docker compose logs db` (e.g. an incompatible data directory from another PostgreSQL major version) |
| Tasks disappeared after restart | `down -v` was used (volume deleted), or the volume name/project directory changed |
| `404` on `PATCH`/`DELETE` | That id doesn't exist. Check ids with `GET /tasks` |
| CI didn't run on my branch | Open a PR to `main`; the workflow runs only for PRs to / pushes on `main` |
| Git Bash: `error getting credentials - err: exec: "docker-credential-desktop": executable file not found in %PATH%` | Docker Desktop's `resources\bin` folder is not on the shell's `PATH`. Open a new terminal after installing Docker Desktop, or add that folder to `PATH` (`where docker` in PowerShell shows it) |
| `docker` pull fails with `no such host` | Network/DNS issue reaching Docker Hub. Retry; check proxy/VPN |
| PowerShell: `Activate.ps1 cannot be loaded because running scripts is disabled` | Allow scripts for this terminal only: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned`, then activate again |
| Windows: `python` opens the Microsoft Store | Use `py -3 -m venv .venv` or install Python from python.org |

## Documentation

- API contract: [`docs/API_SPEC.md`](docs/API_SPEC.md)
- Engineering decisions: [`docs/ENGINEERING_DECISIONS.md`](docs/ENGINEERING_DECISIONS.md)
- Evidence E1–E6 and the division of responsibility: [`evidence/MIDTERM_EVIDENCE.md`](evidence/MIDTERM_EVIDENCE.md)
- AI usage: [`AI_USAGE.md`](AI_USAGE.md)
