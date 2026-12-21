# Engineering decisions

Each component follows the structure **Goal → Choice → Reason → Risk → Verification → Best practice**.
The evidence referenced here (E1–E6, F1–F4) is in [`evidence/MIDTERM_EVIDENCE.md`](../evidence/MIDTERM_EVIDENCE.md).

## Git / Review

- **Goal:** Every change reaches `main` only through a reviewed Pull Request with green CI, and the history stays usable as evidence.
- **Choice:** One branch per change (`feature/api-tests`, `feature/compose-postgres`) and separate `experiment/*` branches for F1/F2. PRs target `main`. The author never approves or merges their own PR: the partner reviews, comments and merges. F1/F2 are opened as **Draft** PRs and never merged. No force-push. Commits use the GitHub no-reply e-mail.
- **Reason:** `main` stays releasable. A second person reads every diff. The PR page records the discussion, the CI result and who merged, which is exactly what E1 has to show.
- **Risk:**
  - A direct push or self-merge to `main` skips review. Merging a red experiment PR would break `main`. A force-push can erase the evidence.
  - Until #13 the rule was only a convention, and **it was broken**. #1, #4, #5, #8 and #9 were merged by the partner after green CI but without a review. #12 and #13 were merged by their own author, without a review. Nothing technical stopped either.
- **Verification:**
  - Every merge happened after green CI, and no history was rewritten.
  - Only #6, #7 and #11 (author AmaraHosen, reviewer and merger baselamara11) had a review and an approval before the merge. #11 also had a change request first.
  - E1 lists every PR with its author, reviewer and merger, including the unreviewed ones.
  - After #13, branch protection was turned on for `main`:
    - a PR with **1 approving review** is required, and stale approvals are dismissed on new commits;
    - **`build-and-test` and `container-smoke` must pass**;
    - no force-push or deletion is allowed;
    - the rules **apply to admins too**.
  - `gh api repos/baselamara11/task-api-midterm/branches/main/protection` shows the rules. A new PR shows "Review required" until the other student approves it. Since only two people have write access, a self-merge is no longer possible.
- **Best practice:** Small, focused PRs. Review comments that ask or suggest something concrete (not just "LGTM"). Branch protection on `main` that requires a PR, one approval and the CI checks. Turn it on at the start, not after the rule has been broken.

## Testing (pytest) and Lint (Ruff)

- **Goal:** Prove the contract in `docs/API_SPEC.md` automatically and catch behaviour changes before they reach `main`.
- **Choice:** `tests/test_tasks_api.py` has 14 tests in four groups (11 from PR #1, 3 added by AmaraHosen in PR #5):
  - success: `POST` → 201, has `id`, status `todo`; tasks listed in id order
  - bad input: empty, missing or 121-character title → 422 and nothing stored; a 120-character title → 201 (boundary)
  - status update: `PATCH` → 200 and persisted; full lifecycle `todo` → `in_progress` → `done` → `todo`; invalid or missing status → 422 and status unchanged
  - errors: unknown id → 404 for `PATCH`/`DELETE`; `DELETE` → 204 with an empty body and leaves the other tasks intact

  The tests use the starter's `client` fixture, which points at an in-memory SQLite database that is fresh for each test.

  **Ruff** keeps the starter's configuration: `E4, E7, E9, F`, line length 100.
- **Reason:** Each test checks a requirement written in the spec, not an implementation detail. That is why F1 (changing the default status) is caught.
  - Where it matters, tests read the data back with `GET` instead of trusting the response. That proves the change was stored.
  - The isolated database makes runs repeatable and never touches `data/tasks.db`.
  - The Ruff rule set catches real defects (syntax errors, undefined names, unused imports) without forcing a style rewrite of starter code we were told not to rewrite. Adding rules like `I` (import sorting) would mean reformatting the starter.
- **Risk:**
  - Tests run on SQLite while Compose uses PostgreSQL, so dialect-specific problems would not be caught.
  - Whitespace-only titles are accepted (documented in the spec as current behaviour), so they are not tested as an error.
  - Ruff does not check formatting.
- **Verification:** `python -m pytest -v` → 13 passed after PR #1, 16 passed after PR #5; `python -m ruff check .` → All checks passed (E2). F1 proves the tests catch a behaviour change: exactly one test fails, with `assert 'done' == 'todo'`.
- **Best practice:** Derive tests from the contract. One behaviour per test. Include boundary values. Isolated fixtures, no shared state. Run the same commands locally and in CI.

## CI (GitHub Actions)

- **Goal:** An automatic quality gate on every PR to `main` and every push to `main`.
- **Choice:** `.github/workflows/ci.yml` has a main job, `build-and-test`, on `ubuntu-latest`. Steps: Checkout (`actions/checkout@v7`), Python 3.12 (`actions/setup-python@v7`, pip cache), install `requirements-dev.txt`, `ruff check .`, `pytest -v`, then `docker build` as a smoke check. The token is read-only (`permissions: contents: read`). Nothing is pushed to a registry.
  A second job, `container-smoke`, was added later on branch `ci/container-smoke`. It runs only after `build-and-test` is green. It:
  - writes a `.env` from `.env.example` with a random password, so no secret is in the repo;
  - starts the real stack with `docker compose up -d --build --wait`;
  - checks `GET /health`, `POST /tasks` and `GET /tasks` against PostgreSQL;
  - runs `docker compose down` (no `-v`) and `up` again, then checks that the task is still there;
  - prints `docker compose ps -a` and the logs if anything fails, and always removes its own test volume.

  Both jobs have `timeout-minutes: 10` (PR #12), because the default is 360 minutes and a normal run takes under a minute. Both jobs are required checks for merging into `main` (see Git / Review).
- **Reason:**
  - The steps run cheapest-first (lint → tests → image build), so failures show up early.
  - The Docker build step catches Dockerfile errors that unit tests cannot see (F2).
  - CI runs the same commands developers run locally, so a red CI can be reproduced.
- **Risk:**
  - Before `container-smoke`, CI only *built* the image and never *ran* it, so a broken `CMD` (F3) or a wrong database host (F4) stayed green. The new job closes that gap. It costs about a minute per run. It also pulls `postgres:16` from Docker Hub, so a Docker Hub outage can turn it red without any code problem.
  - Pushes to feature branches without a PR don't trigger CI.
  - CI uses Python 3.12 while local development used 3.13, so a version-specific problem could pass locally and fail in CI.
- **Verification:** PR #1 run is green. The F1 run goes red at **Tests (pytest)** and the F2 run at **Docker build smoke check** (E3). The fix commits turn them green (E4).
  The `container-smoke` steps were first run locally on a clean copy of `main`, in a separate Compose project, and passed.
  - With the F3 break, `docker compose up --wait` itself fails: `container … api-1 exited (3)`.
  - With the F4 break, `up --wait` at first passed, because the `api` service had no healthcheck and was briefly "running"; only the health step failed, after its retries, with `api Exited (3)`. The `api` service now has a healthcheck on `/health` (PR #11), so with F4 `docker compose up --wait` itself fails: `container … api-1 exited (3)`, exit 1 (checked locally).
- **Best practice:** Least-privilege token, pinned major versions of actions, dependency caching, job timeouts, and the CI checks marked as *required* before merge. That last one is turned on for `main`.

## Dockerfile

- **Goal:** A small, reproducible image that runs the API.
- **Choice:**
  - `python:3.12-slim`.
  - Layer order: `COPY requirements.txt .` → `RUN pip install --no-cache-dir -r requirements.txt` → `COPY app/ ./app/`.
  - A non-root user (`appuser`), and `/app/data` created so the SQLite default works.
  - `CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]`.
  - A `.dockerignore` that excludes `.git`, `.venv`, `.env`, `*.db`, caches, `evidence/`, `tests/` and `docs/`.
- **Reason:**
  - Dependencies change rarely and code changes often. With requirements first, a code change reuses the cached `pip install` layer: the local rebuild showed it as `CACHED`.
  - `RUN` only sees files already copied into the image.
  - `0.0.0.0` is needed so the port published with `-p 8000:8000` is reachable from outside the container.
  - Non-root limits the damage if the app is compromised.
  - `.dockerignore` keeps secrets and local databases out of the build context.
- **Risk:**
  - Putting `RUN pip install` before `COPY requirements.txt` makes the build fail (F2).
  - A wrong module in `CMD` still builds but crashes at runtime (F3).
  - Binding to `127.0.0.1` would make the API unreachable from the host.
  - Note the difference from F2: `COPY . .` *before* `pip install` is not a build error. The build succeeds, but every code change invalidates the cache. That is a performance anti-pattern, not F2.
- **Verification:** `docker build -t task-api:local .` succeeds. `docker run -p 8000:8000` → `GET /health` 200, and `POST /tasks` 201 with SQLite inside the container (E5). The CI Docker build is green.
- **Best practice:** Slim official base image, cache-friendly layer order, `--no-cache-dir`, non-root user, `.dockerignore`, no secrets in the image.

## Docker Compose

- **Goal:** Start the API and its database together with one reproducible command.
- **Choice:** `compose.yaml` defines two services.
  - `db` uses the official PostgreSQL image (details under PostgreSQL).
  - `api` is built from the `Dockerfile` (`pull_policy: build`) and publishes `8000:8000`. Its `DATABASE_URL` points at host **`db`**, and it waits with `depends_on: db: condition: service_healthy`.
  - Credentials come from a local `.env` through `${VAR:?message}` interpolation. The template is `.env.example`.
- **Reason:**
  - On the Compose network every service is reachable by its **service name**. Inside the `api` container, `localhost` means the `api` container itself.
  - The API runs `create_all` at startup, so it must not start before PostgreSQL accepts connections. The `pg_isready` healthcheck plus `service_healthy` guarantees that.
  - The `:?` syntax fails fast, with a clear message, if `.env` is missing.
- **Risk:**
  - With host `localhost` (or a typo like `dbx`), the API fails at startup and the container exits (F4).
  - `depends_on` only orders *startup*. If the database restarts later, the API is not restarted automatically.
  - The `api` healthcheck (PR #11) proves only that **startup** worked. `/health` does not query the database. If `db` stops after startup, `api` stays `(healthy)`, `/health` returns 200 and `/tasks` returns 500. This was checked in the PR #11 review. Plain Compose also does not restart an unhealthy container.
    **Decision (asked in AmaraHosen's review of #14):** keep `/health` as it is.
    - `docs/API_SPEC.md` defines `/health` as liveness that "does **not** test PostgreSQL connectivity", and `tests/test_smoke.py` checks its exact response.
    - A liveness check should not depend on the database. During a DB outage, an orchestrator would restart API containers that are fine, and a restart cannot fix the database.
    - DB connectivity is checked elsewhere: at startup by `create_all`, so a wrong host never becomes healthy (F4), and on every PR by `container-smoke` (`POST`/`GET /tasks` against PostgreSQL, plus persistence).
    - The future improvement is a **separate** readiness endpoint, for example `/ready` that runs `SELECT 1` and returns 503 on failure, used by the Compose healthcheck. It would not change `/health`.
  - A missing `.env` stops `docker compose up`, which is intended.
- **Verification:** `docker compose ps` shows `db` as `(healthy)`, and since PR #11 `api` as well. `POST /tasks` and `GET /tasks` work through PostgreSQL. F4 logs show `connection to server at "127.0.0.1", port 5432 failed: Connection refused`, and the fix restores 201/200 (E6).
- **Best practice:** Use service names, never `localhost`, between containers. Add healthchecks and readiness conditions. Configure through environment variables. Keep no secrets in `compose.yaml`.

## PostgreSQL

- **Goal:** Use a real database server for the containerized deployment instead of a local SQLite file.
- **Choice:**
  - Official `postgres:16` image, the same major version as the course Volumes lab. User, password and database name come from `.env`.
  - Driver URL `postgresql+psycopg://USER:PASSWORD@db:5432/DBNAME` (psycopg 3 from `requirements.txt`).
  - Tables are created by SQLAlchemy `create_all` at API startup, which is starter behaviour, not migrations.
  - Port 5432 is **not** published to the host; only the `api` service reaches it.
- **Reason:** A server database handles concurrent connections and is closer to production. The official image is maintained and supports the standard `POSTGRES_*` environment variables. Not publishing 5432 reduces the attack surface.
- **Risk:**
  - `/health` does not test the database, so it can return 200 while every `/tasks` call fails.
  - `create_all` cannot evolve an existing schema; that would need migrations (e.g. Alembic).
  - The `.env` password lives in plain text on the developer machine.
- **Verification:** A task created with `POST` is returned by `GET` and survives restarts (E6). F4 shows what a wrong host looks like.
- **Best practice:** Pin the major version. Keep secrets out of Git. Don't expose the database port. Treat `/health` as a liveness check only and prove the database with a real query.

## Volume

- **Goal:** Tasks survive when containers are stopped, removed and recreated.
- **Choice:** The named volume `pgdata` is mounted at `/var/lib/postgresql/data`, PostgreSQL's data directory.
- **Reason:** Containers are disposable, but a named volume has its own lifecycle managed by Docker. On Windows it also avoids the permission problems of bind-mounting a host folder into PostgreSQL.
- **Risk:**
  - `docker compose down -v` deletes the volume and every task in it.
  - Reusing the volume with a different PostgreSQL major version fails, because the data directory format is incompatible.
- **Verification:** E6 sequence:
  1. `up -d --build`, then `POST` "Persist me" and `GET` → 1 task.
  2. `docker compose down` without `-v`. The containers are removed, and `docker volume ls` still lists `task-api-starter_pgdata`.
  3. `up -d`, then `GET` → "Persist me" is still there.
- **Best practice:** Never use `-v` in day-to-day work. Back up important data with `pg_dump`. Name volumes clearly. Bump the major version only with a dump/restore plan.
