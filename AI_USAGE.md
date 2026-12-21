# AI usage log

## baselamara11

**Tool:** Claude Code (Anthropic, model Claude Opus 5.5), run inside VS Code on 2026-12-20 and
2026-12-21. It read the files, ran terminal commands on my machine and used my GitHub CLI login. Every commit it
made carries a `Co-Authored-By: Claude` trailer, so its share is visible in `git log`.

### What AI generated or did

| Artifact / action | AI contribution | How it was verified |
|---|---|---|
| Repo setup (`git init`, first commit, GitHub repo, push) | Ran the commands. The first commit is the unchanged starter | `git log`, GitHub repo page |
| `tests/test_tasks_api.py` | Wrote 11 tests from `docs/API_SPEC.md` | `pytest -v` → 13 passed. F1 proves a real behaviour change makes a test fail |
| `Dockerfile`, `.dockerignore` | Wrote both | `docker build`, `docker run`, `GET /health` 200, `POST /tasks` 201 in the container. The rebuild showed the `pip install` layer as `CACHED` |
| `.github/workflows/ci.yml` | Wrote it | Green run on PR #1. Red runs for F1 and F2 at the expected steps |
| `compose.yaml`, `.env.example` | Wrote both. Generated a random password into the local, git-ignored `.env` | `docker compose ps` (db healthy). Persistence: `down`/`up` kept the task. `git check-ignore .env`. Logs scanned for the password before commit |
| F1–F4 experiments | Made the deliberate breaks on experiment branches or locally, captured outputs, and committed the fixes (F1 `eb8159d`, F2 `b2816c8`, F3/F4 restored locally) | Logs in `evidence/logs/`, red → green CI run URLs in `evidence/MIDTERM_EVIDENCE.md` |
| Screenshots E2–E6 | Wrote a small script that opens a real PowerShell console, runs the commands shown at the prompt, and saves a PNG of that window | Each screenshot shows the exact command and its real output. Every one was checked after capture |
| `docs/ENGINEERING_DECISIONS.md`, `README.md`, `evidence/MIDTERM_EVIDENCE.md`, this file | Drafted the text | Every claim is backed by a command output in `evidence/logs/` or a CI run. The README was tested with a fresh `git clone` into an empty folder, following only the README: 13 passed, ruff clean, image built, Compose persistence OK |
| PR descriptions (#1–#4, #8, #9, #10, #12, #13 and #14) | Drafted and opened the PRs as me (author). Closed the experiment PRs #2/#3/#10 unmerged after the fix run was green | PR pages |
| Review and merge of my partner's PRs #6 and #7 | On my explicit instruction, from my account. It inspected each diff and, for #7, also the M9 transcript and all six screenshots. It checked every date, SHA and CI run against GitHub and `git log --graph`, and re-ran `pytest` (16 passed) and `ruff` on the #6 branch. It drafted and posted the review comments (a summary plus inline comments) and the approval. After the approval and a green `CI / build-and-test`, it merged each PR with a merge commit: #6 → `48a7e0b`, #7 → `970843a` | The PR pages show my review and approval before the merge, the inline comments, the green check and the merge commit |
| `container-smoke` CI job (PR #9) and Draft PR #10 | Wrote the second CI job: `compose up --wait`, `/health`, `POST`/`GET /tasks`, then `down`/`up` without `-v` to check the task is still there. Updated the CI parts of `docs/ENGINEERING_DECISIONS.md` and `README.md`. Before opening the PR, ran the job's steps locally on a clean copy of `main` in a separate Compose project, once with the F3 break and once with the F4 break. Opened Draft PR #10 with the F3 break on top of the branch to prove the job catches it in Actions, then closed it unmerged | Run 50767342952 green in both jobs. #10: red run 50767705958 (`container-smoke` fails at **Start API + PostgreSQL**, `api-1 exited (3)`), green run 50768036919 after the fix commit. My partner merged #9 without a pre-merge review, which E1 records |
| Review and merge of my partner's PR #11 (`api` healthcheck) | On my explicit instruction, from my account. Re-ran the normal stack and the F4 break locally in a separate Compose project: `up --wait` exit 0 with both services `(healthy)`, then exit 1 with `api-1 exited (3)`. Also stopped `db` after startup: `api` stayed healthy, `/health` returned 200 and `/tasks` 500. Posted a CHANGES_REQUESTED review (12:40:22 UTC) asking for the four files my partner had described but that were not on the branch, plus a question about what `(healthy)` means. My partner's commit `b544932` with those files had been pushed at 12:39:18, so the request crossed with it. Then it checked every date, SHA and CI run in the new E1 entries against the GitHub API, read the F4 log (no password in it) and both screenshots, approved at 12:53:49 after CI #24 was green, and merged with a merge commit (12:54:03 UTC, `7d5182c`) | The PR #11 page: both reviews, the inline comments, CI #24 green, "baselamara11 merged commit `7d5182c`". CI #26 on `main` after the merge is green in both jobs |
| `timeout-minutes: 10` on both CI jobs (PR #12) | Accepted my partner's post-merge suggestion on #9. Wrote the change and the reply comment on #9. On my explicit instruction, merged #12 from my account **without a partner review** (13:06:58 UTC, `8faf808`) | The workflow YAML parses with both limits set. CI on #12 is green in both jobs (29 s and 42 s). CI #28 on `main` after the merge is green in both jobs |
| Self-merge of PR #13 | On my explicit instruction, to finalize the submission without waiting for my partner, merged #13 from my account **without a partner review**, after both CI jobs were green | The PR #13 page: no review, "baselamara11 merged", green checks |
| Branch protection and PR #14 | On my instruction, turned on branch protection for `main` through the GitHub API: 1 approving review (stale approvals dismissed), `build-and-test` and `container-smoke` required, no force-push or deletion, rules also apply to admins. In `docs/ENGINEERING_DECISIONS.md`, corrected the Git / Review verification, which wrongly said every PR was reviewed and merged by the partner. Added the healthcheck's startup-only limit and the CI timeouts and required checks. Ran a fresh timestamped clean-clone check of the tag at `bf1f0ae` (`evidence/logs/M9_final_clean_clone_tag.txt`). Opened #14 for my partner, who must approve it. After my partner's review question on #14 (should `/health` check the database?), drafted my reply and the follow-up commit that records the decision in `docs/ENGINEERING_DECISIONS.md` | `gh api repos/baselamara11/task-api-midterm/branches/main/protection`. The #14 page shows "Review required" until my partner approves. The log has 16 passed, Ruff clean, both services `(healthy)`, the task kept after `down`/`up`, and no password |
| `midterm-v2` tag | On my instruction, created and pushed the tag on `main` at `44aa105` after PR #8. Moved it to `bf1f0ae` (merge of #13), and once more to the final `main` commit after the last PR, each time after `main` CI was green: deleted the remote tag and pushed it again. No force-push, no commit changed. The name stays `midterm-v2`, as the guide requires | `git ls-remote --tags origin midterm-v2` and the GitHub API show the same SHA as `main` |

### What AI did **not** do

- It did not review or approve any PR that I authored. My PRs #4 (and so #1), #8 and #9 were merged by my partner with their own account. **Exception:** my last two PRs, #12 and #13, were merged by AI from my account on my explicit instruction, without a partner review. They are self-merges and do not count as reviewed PRs. #14 is left for my partner to review and merge, and branch protection makes their approval mandatory. The reviews and merges of my partner's PRs #6, #7 and #11 were done by AI on my instruction, as listed above.
- It did not change the API's business logic, except the intentional F1 break on `experiment/f1-test-failure`, which is never merged.
- It did not commit `.env` or any real secret, and did not force-push.
- It did not take the E1 screenshots. My partner captured them in PR #7 and #11.

### What I check myself before submitting / the defense

- [ ] I can explain every line of `Dockerfile`, `compose.yaml` and `ci.yml`, and every test.
- [ ] I re-ran `pytest`, `ruff`, `docker build` and the Compose persistence check myself.
- [ ] I understand each F1–F4 root cause: why `RUN` can't see an uncopied file, why the build passes but the run fails in F3, and why `localhost` inside the `api` container is not the database.
- [ ] I read the AI-written docs and corrected anything I would not say myself.
- [ ] I read the review comments posted from my account on PR #6, #7 and #11, and I can explain what each one checked.
- [ ] I can explain the `container-smoke` job, why `up --wait` passed on F4 before the `api` healthcheck (PR #11), and why `/health` still returns 200 when `db` is stopped after startup.
- [ ] I know that #12 and #13 were merged from my account without a partner review, and I can say so openly in the defense.
- [ ] I wrote the review of my partner's last PR myself, without AI, and I can explain branch protection and why it would have prevented #12/#13.

## AmaraHosen

**Tool:** Claude Code (Anthropic, model Claude Opus 5.5), run inside VS Code on 2026-12-21 on
branch `feature/hosen-contribution`. It read the repo files and ran terminal and git commands on my
machine. The commit carries a `Co-Authored-By: Claude` trailer, so its share is visible in `git log`.

### What AI generated or did

| Artifact / action | AI contribution | How it was verified |
|---|---|---|
| `tests/test_tasks_api.py` | Drafted 3 new tests from `docs/API_SPEC.md` for gaps the existing suite did not cover: the full status lifecycle (`todo` → `in_progress` → `done` → `todo`, `in_progress` was never tested before), `PATCH` without a `status` field → 422 with the stored status unchanged, and `DELETE` of one task leaving the other tasks intact and still ordered by id | `python -m pytest -v` in a fresh local `.venv` (Python 3.13, `requirements-dev.txt`): 16 passed. `python -m ruff check .`: "All checks passed!" CI on the PR runs the same checks on Python 3.12 |
| `README.md` | Updated the test counts (13 → 16 total, 11 → 14 contract tests). Added one Troubleshooting row for PowerShell refusing to run `Activate.ps1` | Read the rendered diff. The Troubleshooting fix (`Set-ExecutionPolicy -Scope Process`) only affects the current terminal |
| This section | Drafted the text | I read it and corrected anything I would not say myself |
| Branch, commit, push | Ran the git commands. I opened the PRs on GitHub myself | PR pages on GitHub |
| `evidence/MIDTERM_EVIDENCE.md` E1 (PR #6, and PR #7 from `docs/e1-pr4-m9`), `docs/ENGINEERING_DECISIONS.md` test counts | Drafted the text from the GitHub API (PR dates, mergers, reviews, CI runs) and `git log --graph` | Every date, sha and run URL was read back from GitHub. baselamara11 reviewed PR #6 and found the missing PR #4, which the follow-up fixes |
| E1 screenshots (`E1_pr1/4/5/6_*.png`) | Captured the public PR pages with headless Chrome and cropped the empty bottom | Each image was opened and checked: it shows author, reviewers, checks and who merged |
| M9 re-check on `main` | Wrote and ran a script that clones `main` into an empty folder, follows the README steps and logs every command with a timestamp. Opened a real PowerShell console in the clone to take the two M9 screenshots | `logs/M9_clean_clone_main.txt` (16 passed, Ruff clean, Compose persistence). The random `.env` password was checked not to appear in the log. Test stack removed with `down -v` afterwards |
| PR #9 (partner's `container-smoke` job) | On 2026-12-21, read the PR #9 diff and drafted a review question (a job-level `timeout-minutes`) for me to post. I merged PR #9 myself, and **no review or comment was posted before the merge**. After the merge I posted a comment (12:27:46 UTC) in my own words that raises the AI-drafted `timeout-minutes` suggestion and says it is post-merge. It is post-merge feedback, not a pre-merge review | The PR #9 timeline on GitHub: no review or comment from me before the merge (`180c459`, 12:15:18 UTC), then my comment at 12:27:46 UTC, read back from the GitHub API |
| `compose.yaml` `api` healthcheck (PR #11) | Proposed and wrote the healthcheck (Python `urllib` against `/health`, because the slim image has no `curl`). Created the branch, committed and pushed. Merged `main` into the branch after PR #9 and updated the F4 note PR #9 had added to `docs/ENGINEERING_DECISIONS.md`. Drafted the PR text; I opened PR #11 myself | Local test in a separate Compose project: normal stack `up --wait` exit 0 with both services `(healthy)`, and with the F4 break (host `localhost`) `up --wait` exit 1, `api-1 exited (3)`. Transcript `evidence/logs/PR11_api_healthcheck_f4.txt` (random password, not logged; test volume removed). CI on PR #11 green, 2/2 checks |
| `evidence/MIDTERM_EVIDENCE.md` E1 for PR #7, #8, #9 and #11; README Compose lines | Drafted the text from the GitHub REST API (PR dates, mergers, reviews, comments, CI runs) and `git log`. Copied my two GitHub screenshots of PR #11 into `evidence/screenshots/` | Every date, SHA and run URL was read back from GitHub. PR #9 is recorded as merged without a pre-merge review, as the timeline shows |
| Final evidence PR (`docs/evidence-final`): `evidence/MIDTERM_EVIDENCE.md` | Filled in the PR #11 review and merge, added the E1 entries for PR #12, #13 and #14, and corrected three statements that described the moment before #11 was merged (#11 "open", the `timeout-minutes` suggestion "still open", the tag "at `44aa105`"). Also updated the summary row, the tag line and the division of responsibility. Drafted the text from the GitHub REST API (PR dates, reviews, comments, merge commits, CI runs) and baselamara11's merge details on PR #14. Created the branch, committed, pushed and opened the PR from my account, on my instruction. It is left for baselamara11 to review, approve and merge | Every date, SHA and run URL was read back from GitHub; `ci.yml` on `main` checked for `timeout-minutes: 10` in both jobs; `git ls-remote --tags origin midterm-v2` → `9f6ea72` |

### What AI did **not** do

- It did not change the API's business logic (`app/` is untouched).
- It did not review, approve or merge any PR, and did not push to `main` or force-push. My PR is reviewed and merged by my partner (baselamara11).
- It did not commit `.env`, `.venv` or any secret. Each commit stages only the files it changes, listed by name.
- It did not create the `midterm-v2` tag.

### What I check myself before submitting / the defense

- [ ] I can explain each of the 3 new tests and which line of `docs/API_SPEC.md` it checks.
- [ ] I re-ran `python -m pytest -v` and `python -m ruff check .` myself.
- [ ] I confirmed the CI run on my PR is green before asking for the merge.
- [ ] I can explain the `api` healthcheck in `compose.yaml`: why `/health` only answers once PostgreSQL is reachable, and why `up --wait` now fails on F4.
- [ ] I can explain each step of my partner's `container-smoke` CI job (PR #9), and I know I merged PR #9 without a pre-merge review.
