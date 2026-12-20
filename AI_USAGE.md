# AI usage log

## baselamara11

**Tool:** Claude Code (Anthropic, model Claude Opus 5.5), run inside VS Code on 2026-12-20. It
read the files, ran terminal commands on my machine and used my GitHub CLI login. Every commit it
made carries a `Co-Authored-By: Claude` trailer, so its share is visible in `git log`.

### What AI generated or did

| Artifact / action | AI contribution | How it was verified |
|---|---|---|
| Repo setup (`git init`, first commit, GitHub repo, push) | Ran the commands. The first commit is the unchanged starter | `git log`, GitHub repo page |
| `tests/test_tasks_api.py` | Wrote 11 tests from `docs/API_SPEC.md` | `pytest -v` → 13 passed. F1 proves a real behaviour change makes a test fail |
| `Dockerfile`, `.dockerignore` | Wrote both | `docker build`, `docker run`, `GET /health` 200, `POST /tasks` 201 in the container. The rebuild showed the `pip install` layer as `CACHED` |
| `.github/workflows/ci.yml` | Wrote it | Green run on PR #1. Red runs for F1 and F2 at the expected steps |
| `compose.yaml`, `.env.example` | Wrote both. Generated a random password into the local, git-ignored `.env` | `docker compose ps` (db healthy). Persistence: `down`/`up` kept the task. `git check-ignore .env`. Logs scanned for the password before commit |
| F1–F4 experiments | Made the deliberate breaks on experiment branches or locally, captured outputs, restored the fix (F3, F4) | Logs in `evidence/logs/`, CI run URLs in `evidence/MIDTERM_EVIDENCE.md` |
| `docs/ENGINEERING_DECISIONS.md`, `README.md`, `evidence/MIDTERM_EVIDENCE.md`, this file | Drafted the text | Every claim is backed by a command output in `evidence/logs/` or a CI run. The README was tested with a fresh `git clone` into an empty folder, following only the README: 13 passed, ruff clean, image built, Compose persistence OK |
| PR descriptions (#1, #2, #3) | Drafted and opened the PRs as me (author) | PR pages |

### What AI did **not** do

- It did not review, approve or merge any PR. Review and merge are done by my partner on GitHub, with their own account.
- It did not change the API's business logic, except the intentional F1 break on `experiment/f1-test-failure`, which is never merged.
- It did not commit `.env` or any real secret, and did not force-push.
- It did not take the screenshots in `evidence/screenshots/`. I take those myself.

### What I check myself before submitting / the defense

- [ ] I can explain every line of `Dockerfile`, `compose.yaml` and `ci.yml`, and every test.
- [ ] I re-ran `pytest`, `ruff`, `docker build` and the Compose persistence check myself.
- [ ] I understand each F1–F4 root cause: why `RUN` can't see an uncopied file, why the build passes but the run fails in F3, and why `localhost` inside the `api` container is not the database.
- [ ] I read the AI-written docs and corrected anything I would not say myself.

## AmaraHosen

_To be filled in by AmaraHosen: what AI help (if any) was used for their PR(s) and review, and how it was verified. If none, write "No AI assistance used"._
