# Midterm evidence (fill in as a team)

Repository: https://github.com/baselamara11/task-api-midterm · Team: **baselamara11**, **AmaraHosen**
Raw terminal transcripts (real output, captured with timestamps and the project path) are in
[`evidence/logs/`](logs/). Screenshots are in [`evidence/screenshots/`](screenshots/).
`<…>` marks a value that only exists after a GitHub step that a person must still do.

**About the screenshots (E2–E6):** They were captured on 2026-12-20, between 22:52 and 22:58, from a Windows PowerShell console in the project folder. Each command was typed at the prompt and run as shown.
- The screenshots are a second run of the same steps as the text logs, so ids, times and container ids differ from the logs.
- POST requests use `Invoke-WebRequest`, because Windows PowerShell 5.1 mangles the JSON quotes for `curl.exe -d`.
- `docker compose --progress quiet up -d` is used only to keep the BuildKit output off the screen. The work done is the same.
- The E6 screenshots show task ids from 1 upward, because the `pgdata` volume still holds every task from the earlier runs. That is itself persistence evidence.
- E3/E4 CI screenshots use `gh run view`, which shows the real GitHub Actions runs linked below.

| Evidence | Link / screenshot | Date | Student | What does it prove? |
|---|---|---|---|---|
| E1 PR + review | PR [#1](https://github.com/baselamara11/task-api-midterm/pull/1), [#4](https://github.com/baselamara11/task-api-midterm/pull/4), [#5](https://github.com/baselamara11/task-api-midterm/pull/5), [#6](https://github.com/baselamara11/task-api-midterm/pull/6) · `screenshots/E1_pr1_merged.png`, `screenshots/E1_pr4_merged.png`, `screenshots/E1_pr5_merged.png`, `screenshots/E1_pr6_review_merged.png` | 2026-12-20 | baselamara11 (author #1, #4), AmaraHosen (author #5, #6) | Different authors, green CI, the partner merged. #1, #4 and #5 were merged without a review comment; **#6 has a written review and approval before the merge** |
| E2 Local tests | [`logs/E2_local_pytest_ruff.txt`](logs/E2_local_pytest_ruff.txt) · `screenshots/E2_local_pytest_ruff.png` | 2026-12-20 | baselamara11 | 13 tests pass (11 new), Ruff clean |
| E3 Failed CI | F1 https://github.com/baselamara11/task-api-midterm/actions/runs/50674244460 · F2 https://github.com/baselamara11/task-api-midterm/actions/runs/50674284315 · `screenshots/E3_F1_red_ci.png`, `screenshots/E3_F2_red_ci.png` | 2026-12-20 | baselamara11 | CI catches a behaviour change (tests) and a broken Dockerfile (build) |
| E4 Fixed green CI | F1 fix https://github.com/baselamara11/task-api-midterm/actions/runs/50678165084 · F2 fix https://github.com/baselamara11/task-api-midterm/actions/runs/50678254065 · `screenshots/E4_F1_green_ci.png`, `screenshots/E4_F2_green_ci.png` | 2026-12-20 | baselamara11 | Each fix commit turns CI green |
| E5 Docker build + health | [`logs/E5_docker_build_run_health.txt`](logs/E5_docker_build_run_health.txt), [`logs/E5_f3_container_runtime_failure.txt`](logs/E5_f3_container_runtime_failure.txt) · `screenshots/E5_docker_health.png`, `screenshots/E5_f3_logs.png`, `screenshots/E5_f3_fix.png` | 2026-12-20 | baselamara11 | Image builds and serves `/health` 200. F3 runtime failure diagnosed and fixed |
| E6 Compose API + PostgreSQL | [`logs/E6_compose_persistence.txt`](logs/E6_compose_persistence.txt), [`logs/E6_f4_compose_db_host_failure.txt`](logs/E6_f4_compose_db_host_failure.txt) · `screenshots/E6_compose_persistence_1_create.png`, `screenshots/E6_compose_persistence_2_after_restart.png`, `screenshots/E6_f4_logs.png`, `screenshots/E6_f4_fix.png` | 2026-12-20 | baselamara11 | DB healthy, data survives `down`/`up` (named volume). F4 diagnosed and fixed |

---

## E1 – Pull Requests with mutual review and merge

**PR #1: API tests, Dockerfile and CI** (author: baselamara11 → merger: AmaraHosen)
- **Date / Student:** 2026-12-20 20:02 UTC opened by baselamara11 · marked merged 2026-12-20 22:47:40 UTC, merger shown as AmaraHosen
- **Link:** https://github.com/baselamara11/task-api-midterm/pull/1 · CI run (green): https://github.com/baselamara11/task-api-midterm/actions/runs/50673240815
- **Result:** PR #1 has **no merge commit of its own**. PR #4 (below), whose branch already contained PR #1's three commits, was merged first, at 22:47:39 UTC. Because `65471b4` (PR #1's head) was then already on `main`, GitHub marked PR #1 as merged one second later and credits the merge to AmaraHosen. **No review comment or approval was left.** See PR #6 for a review done before merging.
- **Root cause:** Not a failure. The rule is "no self-approval or self-merge": the author is not the reviewer or the merger.
- **Fix:** None needed for the code. The missing review is made up for on PR #6.
- **Verification:** The PR page shows author `baselamara11`, "Reviewers: No reviews", the green check and "AmaraHosen merged commit `65471b4`". `git log --graph` shows `65471b4` only inside the PR #4 merge `08cb762`. Screenshot `screenshots/E1_pr1_merged.png`.

**PR #4: Add Docker Compose with PostgreSQL, docs and evidence** (author: baselamara11 → merger: AmaraHosen)
- **Date / Student:** 2026-12-20 20:16 UTC opened by baselamara11 · merged 2026-12-20 22:47:39 UTC by AmaraHosen as `08cb762`
- **Link:** https://github.com/baselamara11/task-api-midterm/pull/4 · CI run (green): https://github.com/baselamara11/task-api-midterm/actions/runs/50679175320
- **Result:** Merged after green CI. The branch was based on `feature/api-tests`, so this one merge brought PR #1's commits and the Compose/docs/evidence commits onto `main` (8 commits). **No review comment or approval was left before the merge.**
- **Root cause:** Not a failure. The PR description asked for PR #1 to be merged first; PR #4 was merged first instead, which is why PR #1 has no separate merge commit.
- **Fix:** None needed for the code. The missing review is made up for on PR #6.
- **Verification:** The PR page shows author `baselamara11`, "Reviewers: No reviews", the green check and "AmaraHosen merged commit `08cb762`". Screenshot `screenshots/E1_pr4_merged.png`.

**PR #5: Add status-lifecycle, PATCH and DELETE tests; update README and AI_USAGE.md** (author: AmaraHosen → merger: baselamara11)
- **Date / Student:** 2026-12-20 23:27 UTC opened by AmaraHosen · merged 2026-12-20 23:30 UTC by baselamara11
- **Link:** https://github.com/baselamara11/task-api-midterm/pull/5 · CI run (green): https://github.com/baselamara11/task-api-midterm/actions/runs/50694753380 · `main` after merge (green): https://github.com/baselamara11/task-api-midterm/actions/runs/50695048921
- **Result:** 3 new tests (status lifecycle incl. `in_progress`, `PATCH` without `status` → 422, `DELETE` leaves other tasks intact), README test counts and a troubleshooting row, AmaraHosen's section in `AI_USAGE.md`. Locally `16 passed`, Ruff clean. Merged by baselamara11 after green CI. **No review comment or approval was left before the merge.**
- **Root cause:** Not a failure; roles swapped relative to PR #1.
- **Fix:** None needed for the code. The missing review is made up for on PR #6.
- **Verification:** The PR page shows author `AmaraHosen`, "Reviewers: No reviews", the green check and "baselamara11 merged commit `fa3338e`". Screenshot `screenshots/E1_pr5_merged.png`.

**PR #6: Fill in E1 evidence for PR #1 and PR #5; update test counts** (author: AmaraHosen → reviewer/merger: baselamara11)
- **Date / Student:** 2026-12-20 opened by AmaraHosen · **reviewed and approved 23:46:16 UTC**, merged 23:46:40 UTC by baselamara11 as `48a7e0b`
- **Link:** https://github.com/baselamara11/task-api-midterm/pull/6 · CI run (green): https://github.com/baselamara11/task-api-midterm/actions/runs/50695825999
- **Result:** A real review before the merge. baselamara11 checked the E1 dates and CI runs against GitHub, re-ran `pytest` (`16 passed`) and `ruff` locally on `bf49555`, and left two line comments:
  - an accuracy point: PR #1 has no merge commit of its own, because PR #4 was merged first, and PR #4 is missing from E1;
  - a confirmation of his "Division of responsibility" row, explaining each of the three PR #5 tests.
- **Root cause:** PR #1, #4 and #5 were merged without a written review. PR #6 is the first PR reviewed the way the team workflow requires.
- **Fix:** The accuracy point is fixed in the follow-up PR from `docs/e1-pr4-m9` (PR #1 entry corrected, PR #4 entry added).
- **Verification:** The PR page shows author `AmaraHosen`, "baselamara11 approved these changes", the review text and both line comments, then "baselamara11 merged commit `48a7e0b`", 1 check passed. Screenshot `screenshots/E1_pr6_review_merged.png`.

## E2 – Local tests and lint

- **Date / Student:** 2026-12-20 22:00 / baselamara11 (branch `feature/api-tests`)
- **Command:** `python -m pytest -v` and `python -m ruff check .` in `C:\Users\user\task-api-starter` (venv, Python 3.13.0)
- **Result:** `13 passed` (2 starter smoke tests + 11 new tests) · `All checks passed!`
- **Root cause:** Not a failure. Baseline check that the new tests match `docs/API_SPEC.md`.
- **Fix:** None needed.
- **Verification:** Full transcript in [`logs/E2_local_pytest_ruff.txt`](logs/E2_local_pytest_ruff.txt). Excerpt:

```text
[2026-12-20 22:00:32] baselamara11@DESKTOP-58FUT5S:/c/Users/user/task-api-starter$ .venv/Scripts/python.exe -m pytest -v -p no:cacheprovider
rootdir: C:\Users\user\task-api-starter
collecting ... collected 13 items

tests/test_smoke.py::test_health PASSED                                  [  7%]
tests/test_smoke.py::test_initial_tasks_empty PASSED                     [ 15%]
tests/test_tasks_api.py::test_create_task_starts_as_todo PASSED          [ 23%]
tests/test_tasks_api.py::test_created_task_is_listed_in_id_order PASSED  [ 30%]
tests/test_tasks_api.py::test_create_task_with_invalid_title_returns_422[empty-title] PASSED [ 38%]
tests/test_tasks_api.py::test_create_task_with_invalid_title_returns_422[title-121-chars] PASSED [ 46%]
tests/test_tasks_api.py::test_create_task_with_invalid_title_returns_422[missing-title] PASSED [ 53%]
tests/test_tasks_api.py::test_create_task_accepts_title_of_exactly_120_chars PASSED [ 61%]
tests/test_tasks_api.py::test_patch_task_status_to_done PASSED           [ 69%]
tests/test_tasks_api.py::test_patch_task_with_invalid_status_returns_422 PASSED [ 76%]
tests/test_tasks_api.py::test_patch_unknown_task_returns_404 PASSED      [ 84%]
tests/test_tasks_api.py::test_delete_unknown_task_returns_404 PASSED     [ 92%]
tests/test_tasks_api.py::test_delete_task_returns_204_and_removes_it PASSED [100%]
======================== 13 passed, 1 warning in 0.23s ========================

[2026-12-20 22:00:34] baselamara11@DESKTOP-58FUT5S:/c/Users/user/task-api-starter$ .venv/Scripts/python.exe -m ruff check .
All checks passed!
```

## E3 – Red CI (F1 and F2)

### E3 – F1: failing API test
- **Date / Student:** 2026-12-20 22:12 / baselamara11
- **Link:** Draft PR https://github.com/baselamara11/task-api-midterm/pull/2 · red run https://github.com/baselamara11/task-api-midterm/actions/runs/50674244460 (commit `f5d788d`)
- **Result:** Job `build-and-test` failed at step **Tests (pytest)**; Docker build was skipped.
  `FAILED tests/test_tasks_api.py::test_create_task_starts_as_todo - AssertionError: assert 'done' == 'todo'`
  The same failure reproduces locally (`1 failed, 12 passed`): [`logs/E3_f1_local_pytest_red.txt`](logs/E3_f1_local_pytest_red.txt)
- **Root cause:** `create_task` in `app/main.py` was changed to create tasks with `status="done"`. `API_SPEC.md` requires that *new tasks start with `todo`*. The test expected `todo` and got `done`. The test was not modified; the behaviour change is what the test caught.
- **Fix:** Commit `eb8159d` ("Fix F1: restore default task status "todo"") restores `status="todo"`. The test was not touched.
- **Verification:** Locally `13 passed` ([`logs/E4_f1_local_pytest_green.txt`](logs/E4_f1_local_pytest_green.txt)). Green run https://github.com/baselamara11/task-api-midterm/actions/runs/50678165084 (E4).

### E3 – F2: Docker build fails
- **Date / Student:** 2026-12-20 22:13 / baselamara11
- **Link:** Draft PR https://github.com/baselamara11/task-api-midterm/pull/3 · red run https://github.com/baselamara11/task-api-midterm/actions/runs/50674284315 (commit `d8c10c4`)
- **Result:** Lint and Tests passed, then step **Docker build smoke check** failed:
  `ERROR: Could not open requirements file: [Errno 2] No such file or directory: 'requirements.txt'`
  The same failure reproduces locally: [`logs/E3_f2_local_docker_build_red.txt`](logs/E3_f2_local_docker_build_red.txt)
- **Root cause:** `RUN pip install -r requirements.txt` was moved above `COPY requirements.txt .`. A `RUN` step only sees files already copied into the image, so `requirements.txt` did not exist in `/app` at that point. Tests can't detect this; only the image build does.
- **Fix:** Commit `b2816c8` restores the order `COPY requirements.txt .` → `RUN pip install` → `COPY app/ ./app/`. That order is also the cache best practice: dependencies change rarely, so the install layer stays cached across code changes.
  *Not the same as F2:* `COPY . .` before `pip install` **builds successfully**. It is only a cache anti-pattern (every code change reinstalls the dependencies).
- **Verification:** Local `docker build --no-cache` succeeds ([`logs/E4_f2_local_docker_build_green.txt`](logs/E4_f2_local_docker_build_green.txt)). Green run https://github.com/baselamara11/task-api-midterm/actions/runs/50678254065 (E4).

## E4 – Fix commits and green CI

| Experiment | Red run (E3) | Fix commit | Green run URL | Date / Student |
|---|---|---|---|---|
| F1 (status `todo`) | [50674244460](https://github.com/baselamara11/task-api-midterm/actions/runs/50674244460) @ `f5d788d` | [`eb8159d`](https://github.com/baselamara11/task-api-midterm/commit/eb8159d) on `experiment/f1-test-failure` | https://github.com/baselamara11/task-api-midterm/actions/runs/50678165084 | 2026-12-20 22:49 / baselamara11 |
| F2 (Dockerfile order) | [50674284315](https://github.com/baselamara11/task-api-midterm/actions/runs/50674284315) @ `d8c10c4` | [`b2816c8`](https://github.com/baselamara11/task-api-midterm/commit/b2816c8) on `experiment/f2-docker-build` | https://github.com/baselamara11/task-api-midterm/actions/runs/50678254065 | 2026-12-20 22:49 / baselamara11 |
| Baseline (PR #1) | n/a | `65471b4` on `feature/api-tests` | https://github.com/baselamara11/task-api-midterm/actions/runs/50673240815 | 2026-12-20 / baselamara11 |

- **Result:** Every step is green in both fix runs: Lint, Tests (pytest) and Docker build smoke check. Screenshots `screenshots/E4_F1_green_ci.png`, `screenshots/E4_F2_green_ci.png`.
- **Root cause:** See E3.
- **Fix:** The commits above. Each is a new commit on top of the break (no force-push), so the red → green history stays visible.
- **Verification:** Draft PRs [#2](https://github.com/baselamara11/task-api-midterm/pull/2) and [#3](https://github.com/baselamara11/task-api-midterm/pull/3) show red, then green, on the same PR. Both were then **closed without merging**, with a comment linking both runs.

## E5 – Docker build, run, health, and F3

### E5 – Build and run
- **Date / Student:** 2026-12-20 22:01 / baselamara11
- **Command:** `docker build -t task-api:local .` → `docker run -d --name task-api-test -p 8000:8000 task-api:local` → `curl -i http://127.0.0.1:8000/health`
- **Result:** Build OK. The container is `Up`. `/health` → `HTTP/1.1 200 OK {"status":"ok"}`. `POST /tasks` → 201 (SQLite inside the container).
- **Root cause:** Not a failure.
- **Fix:** None needed.
- **Verification:** [`logs/E5_docker_build_run_health.txt`](logs/E5_docker_build_run_health.txt). Excerpt:

```text
[2026-12-20 22:01:48] baselamara11@DESKTOP-58FUT5S:/c/Users/user/task-api-starter$ docker ps -a --filter name=task-api-test
CONTAINER ID   IMAGE            COMMAND                  CREATED         STATUS         PORTS                                         NAMES
207276999e8c   task-api:local   "uvicorn app.main:ap…"   5 seconds ago   Up 4 seconds   0.0.0.0:8000->8000/tcp, [::]:8000->8000/tcp   task-api-test

[2026-12-20 22:01:48] baselamara11@DESKTOP-58FUT5S:/c/Users/user/task-api-starter$ curl -i -s http://127.0.0.1:8000/health
HTTP/1.1 200 OK
server: uvicorn
content-type: application/json

{"status":"ok"}

[2026-12-20 22:01:48] baselamara11@DESKTOP-58FUT5S:/c/Users/user/task-api-starter$ docker logs task-api-test
INFO:     Started server process [1]
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     172.17.0.1:58666 - "GET /health HTTP/1.1" 200 OK
```

### E5 – F3: the container fails at runtime (local only, not in CI)
- **Date / Student:** 2026-12-20 22:11 / baselamara11
- **Command:** `CMD` changed to `app.mainx:app` → `docker build -t task-api:f3 .` → `docker run -d --name task-api-f3 -p 8000:8000 task-api:f3` → `docker ps -a` → `docker logs task-api-f3`
- **Result:** The build **succeeded** (exit 0). The container exited immediately with `Exited (3)`; `curl /health` → connection refused (exit 7).
- **Root cause:** `CMD` is only executed when the container *starts*, not during `docker build`. The image is valid, but uvicorn can't import the module `app.mainx` (the file is `app/main.py`). That's why the build passed and the run failed. CI only builds, so CI would stay green.
- **Fix:** `git restore Dockerfile` (back to `app.main:app`), rebuild, run.
- **Verification:** The container is `Up` and `/health` → 200. Full transcript: [`logs/E5_f3_container_runtime_failure.txt`](logs/E5_f3_container_runtime_failure.txt). Excerpt:

```text
-CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
+CMD ["uvicorn", "app.mainx:app", "--host", "0.0.0.0", "--port", "8000"]

[2026-12-20 22:11:35] baselamara11@DESKTOP-58FUT5S:/c/Users/user/task-api-starter$ docker ps -a --filter name=task-api-f3
CONTAINER ID   IMAGE         COMMAND                  CREATED         STATUS                     PORTS     NAMES
166e478cf73e   task-api:f3   "uvicorn app.mainx:a…"   4 seconds ago   Exited (3) 3 seconds ago             task-api-f3

[2026-12-20 22:11:35] baselamara11@DESKTOP-58FUT5S:/c/Users/user/task-api-starter$ docker logs task-api-f3
ERROR:    Error loading ASGI app. Could not import module "app.mainx".
=== FIX ===
[2026-12-20 22:11:44] baselamara11@DESKTOP-58FUT5S:/c/Users/user/task-api-starter$ docker ps -a --filter name=task-api-f3
61e82203202f   task-api:local   "uvicorn app.main:ap…"   5 seconds ago   Up 4 seconds   0.0.0.0:8000->8000/tcp, [::]:8000->8000/tcp   task-api-f3

[2026-12-20 22:11:45] baselamara11@DESKTOP-58FUT5S:/c/Users/user/task-api-starter$ curl -i -s -w '\n' http://127.0.0.1:8000/health
HTTP/1.1 200 OK
{"status":"ok"}
```

## E6 – Compose: API + PostgreSQL, persistence, and F4

### E6 – Persistence with a named volume
- **Date / Student:** 2026-12-20 22:10 / baselamara11
- **Command:** `docker compose up -d --build` → `docker compose ps` → `POST /tasks {"title":"Persist me"}` → `GET /tasks` → `docker compose down` (**without `-v`**) → `docker volume ls` → `docker compose up -d` → `GET /tasks`
- **Result:** `db` is `(healthy)`. The task was created (201) and is still returned after `down`/`up`.
- **Root cause:** Not a failure. Containers are deleted by `down`, but the named volume `task-api-starter_pgdata` (PostgreSQL's `/var/lib/postgresql/data`) is kept.
- **Fix:** None needed. (Note: the first attempt didn't start because Docker Hub couldn't be reached (DNS `no such host` while pulling `postgres:16`). It was retried once the image had been pulled; the transcript is from the clean retry. The output of that failed first attempt was not kept.)
- **Verification:** [`logs/E6_compose_persistence.txt`](logs/E6_compose_persistence.txt). Excerpt:

```text
[2026-12-20 22:10:20] baselamara11@DESKTOP-58FUT5S:/c/Users/user/task-api-starter$ docker compose ps
NAME                     IMAGE              COMMAND                  SERVICE   CREATED         STATUS                   PORTS
task-api-starter-api-1   task-api:compose   "uvicorn app.main:ap…"   api       7 seconds ago   Up 1 second              0.0.0.0:8000->8000/tcp, [::]:8000->8000/tcp
task-api-starter-db-1    postgres:16        "docker-entrypoint.s…"   db        7 seconds ago   Up 7 seconds (healthy)   5432/tcp

[2026-12-20 22:10:21] baselamara11@DESKTOP-58FUT5S:/c/Users/user/task-api-starter$ curl -i -s -w '\n' -X POST http://127.0.0.1:8000/tasks -H 'Content-Type: application/json' -d '{"title":"Persist me"}'
HTTP/1.1 201 Created
{"id":1,"title":"Persist me","status":"todo"}

[2026-12-20 22:10:21] baselamara11@DESKTOP-58FUT5S:/c/Users/user/task-api-starter$ curl -i -s -w '\n' http://127.0.0.1:8000/tasks
HTTP/1.1 200 OK
[{"id":1,"title":"Persist me","status":"todo"}]

[2026-12-20 22:10:21] baselamara11@DESKTOP-58FUT5S:/c/Users/user/task-api-starter$ docker compose down
 Container task-api-starter-api-1 Removed
 Container task-api-starter-db-1 Removed
 Network task-api-starter_default Removed

[2026-12-20 22:10:23] baselamara11@DESKTOP-58FUT5S:/c/Users/user/task-api-starter$ docker volume ls --filter name=task-api-starter_pgdata
DRIVER    VOLUME NAME
local     task-api-starter_pgdata

[2026-12-20 22:10:23] baselamara11@DESKTOP-58FUT5S:/c/Users/user/task-api-starter$ docker compose up -d
 Container task-api-starter-db-1 Healthy
 Container task-api-starter-api-1 Started

[2026-12-20 22:10:32] baselamara11@DESKTOP-58FUT5S:/c/Users/user/task-api-starter$ curl -i -s -w '\n' http://127.0.0.1:8000/tasks
HTTP/1.1 200 OK
[{"id":1,"title":"Persist me","status":"todo"}]
```

### E6 – F4: the API can't reach the database (local only)
- **Date / Student:** 2026-12-20 22:10 / baselamara11
- **Command:** In `compose.yaml`, `DATABASE_URL` host changed from `@db:5432` to `@localhost:5432` → `docker compose up -d` → `docker compose ps -a` → `docker compose logs api`
- **Result:** `db` stayed `(healthy)`, but `api` exited with `Exited (3)`. Log: `psycopg.OperationalError: connection failed: connection to server at "127.0.0.1", port 5432 failed: Connection refused` … `ERROR: Application startup failed. Exiting.` `GET /tasks` → connection refused.
- **Root cause:** Every container has its own network namespace. Inside the `api` container, `localhost` / `127.0.0.1` is the `api` container itself, where nothing listens on 5432. PostgreSQL is reachable on the Compose network by its **service name `db`**. The API calls `create_all` at startup, so it fails right away and exits. `/health` would not reveal this, because it doesn't query the DB.
- **Fix:** `git restore compose.yaml` (host back to `db`) → `docker compose up -d`.
- **Verification:** `api` is `Up`. `POST /tasks {"title":"After F4 fix"}` → 201 and `GET /tasks` returns both tasks, so "Persist me" also survived the experiment. Full transcript: [`logs/E6_f4_compose_db_host_failure.txt`](logs/E6_f4_compose_db_host_failure.txt). Excerpt:

```text
-      DATABASE_URL: postgresql+psycopg://${POSTGRES_USER}:${POSTGRES_PASSWORD}@db:5432/${POSTGRES_DB}
+      DATABASE_URL: postgresql+psycopg://${POSTGRES_USER}:${POSTGRES_PASSWORD}@localhost:5432/${POSTGRES_DB}

[2026-12-20 22:11:04] baselamara11@DESKTOP-58FUT5S:/c/Users/user/task-api-starter$ docker compose ps -a
NAME                     IMAGE              COMMAND                  SERVICE   CREATED          STATUS                     PORTS
task-api-starter-api-1   task-api:compose   "uvicorn app.main:ap…"   api       9 seconds ago    Exited (3) 7 seconds ago
task-api-starter-db-1    postgres:16        "docker-entrypoint.s…"   db        39 seconds ago   Up 39 seconds (healthy)    5432/tcp

[2026-12-20 22:11:04] baselamara11@DESKTOP-58FUT5S:/c/Users/user/task-api-starter$ docker compose logs api
api-1  | psycopg.OperationalError: connection failed: connection to server at "127.0.0.1", port 5432 failed: Connection refused
api-1  | 	Is the server running on that host and accepting TCP/IP connections?
api-1  | ERROR:    Application startup failed. Exiting.
=== FIX ===
[2026-12-20 22:11:12] baselamara11@DESKTOP-58FUT5S:/c/Users/user/task-api-starter$ curl -i -s -w '\n' -X POST http://127.0.0.1:8000/tasks -H 'Content-Type: application/json' -d '{"title":"After F4 fix"}'
HTTP/1.1 201 Created
{"id":2,"title":"After F4 fix","status":"todo"}

[2026-12-20 22:11:12] baselamara11@DESKTOP-58FUT5S:/c/Users/user/task-api-starter$ curl -i -s -w '\n' http://127.0.0.1:8000/tasks
HTTP/1.1 200 OK
[{"id":1,"title":"Persist me","status":"todo"},{"id":2,"title":"After F4 fix","status":"todo"}]
```

## Reproducibility: clean clone following only the README (M9)

- **Date / Student:** 2026-12-20 22:20 / baselamara11
- **Command:** `git clone -b feature/compose-postgres https://github.com/baselamara11/task-api-midterm.git` into an empty folder, then only the README steps: venv → `pip install -r requirements-dev.txt` → `pytest` → `ruff check .` → `docker build` → `cp .env.example .env` → `docker compose up -d --build` → POST → `down` → `up -d` → GET.
- **Result:** `13 passed`. `All checks passed!` The image built. `api Up`, `db Up (healthy)`. "Persist me" was returned after `down`/`up`.
- **Root cause / Fix:** No README gaps found. The throwaway stack was then removed with `docker compose down -v` (test volume only).
- **Verification:** Repeated on `main` after PR #6 was merged (below).

**M9 re-check on `main`**
- **Date / Student:** 2026-12-21 01:52–01:57 (local time) / AmaraHosen
- **Command:** `git clone https://github.com/baselamara11/task-api-midterm.git task-api-m9` (default branch `main`, HEAD `48a7e0b`) into an empty folder, then only the README steps: venv (Python 3.13) → `pip install -r requirements-dev.txt` → `pytest -v` → `ruff check .` → `docker build` → `cp .env.example .env` (random `POSTGRES_PASSWORD`, not logged) → `docker compose up -d --build` → POST → GET → `down` (no `-v`) → `up -d` → GET.
- **Result:** `16 passed`. `All checks passed!` The image built. `api Up`, `db Up (healthy)`. "Persist me (M9 on main)" was still returned after `down`/`up`, and again after a second `down`/`up` shown in the screenshot.
- **Root cause / Fix:** No README gap in the steps themselves. One environment problem on the first attempt: from Git Bash, `docker compose up` failed pulling `postgres:16` with `error getting credentials - err: exec: "docker-credential-desktop": executable file not found in %PATH%`. Docker Desktop's `resources\bin` folder was not on Git Bash's `PATH`. After adding it, the run was repeated from a fresh clone; the transcript is from that clean run. A Troubleshooting row was added to the README. The test stack was then removed with `docker compose down -v` (test volume `task-api-m9_pgdata` only).
- **Verification:** Transcript [`logs/M9_clean_clone_main.txt`](logs/M9_clean_clone_main.txt). Screenshots `screenshots/M9_1_tests_lint.png` (clone HEAD, `.env` ignored, 16 passed, Ruff clean) and `screenshots/M9_2_compose_persistence.png` (live `down` → volume kept → `up -d` → task still there), taken from a real PowerShell console in the clone folder.

---

## Division of responsibility

| Student | Branch / PR | Main contribution | Partner's component I can explain |
|---|---|---|---|
| baselamara11 | `feature/api-tests` (PR #1), `feature/compose-postgres` (PR #4), `experiment/f1-test-failure` (Draft PR #2, closed unmerged), `experiment/f2-docker-build` (Draft PR #3, closed unmerged) | API tests, Dockerfile, CI workflow, Compose + PostgreSQL, F1–F4, docs and evidence | Additional API tests and test counts (PR #5) |
| AmaraHosen | `feature/hosen-contribution` (PR #5), `docs/evidence-e1` (PR #6), `docs/e1-pr4-m9` (follow-up PR); merger of PR #4 (and so PR #1) | 3 extra API tests (status lifecycle, `PATCH` without `status`, `DELETE` leaves other tasks), README update, E1 evidence and screenshots, M9 re-check on `main` | Compose healthcheck and the `pgdata` named volume (E6) |
