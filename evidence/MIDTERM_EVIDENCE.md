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
| E1 PR + review | PR [#1](https://github.com/baselamara11/task-api-midterm/pull/1), [#4](https://github.com/baselamara11/task-api-midterm/pull/4), [#5](https://github.com/baselamara11/task-api-midterm/pull/5), [#6](https://github.com/baselamara11/task-api-midterm/pull/6), [#7](https://github.com/baselamara11/task-api-midterm/pull/7), [#8](https://github.com/baselamara11/task-api-midterm/pull/8), [#9](https://github.com/baselamara11/task-api-midterm/pull/9), [#11](https://github.com/baselamara11/task-api-midterm/pull/11), [#12](https://github.com/baselamara11/task-api-midterm/pull/12), [#13](https://github.com/baselamara11/task-api-midterm/pull/13), [#14](https://github.com/baselamara11/task-api-midterm/pull/14) · `screenshots/E1_pr1_merged.png`, `screenshots/E1_pr4_merged.png`, `screenshots/E1_pr5_merged.png`, `screenshots/E1_pr6_review_merged.png`, `screenshots/E1_pr11_ci_runs.png`, `screenshots/E1_pr11_open_checks.png` · [`logs/PR11_api_healthcheck_f4.txt`](logs/PR11_api_healthcheck_f4.txt) | 2026-12-20 – 2026-12-21 | baselamara11 (author #1, #4, #8, #9, #12, #13, #14), AmaraHosen (author #5, #6, #7, #11) | Green CI on every PR. **#6, #7, #11 and #14 have a written review and approval before the merge, by the partner** (#11 after a "changes requested" round). #1, #4, #5, #8 and #9 were merged by the partner without a pre-merge review. #12 and #13 were self-merged by their author and do not count as reviewed. Since #14, branch protection on `main` requires 1 approval |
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
- **Fix:** The accuracy point is fixed in PR #7 from `docs/e1-pr4-m9` (PR #1 entry corrected, PR #4 entry added).
- **Verification:** The PR page shows author `AmaraHosen`, "baselamara11 approved these changes", the review text and both line comments, then "baselamara11 merged commit `48a7e0b`", 1 check passed. Screenshot `screenshots/E1_pr6_review_merged.png`.

**PR #7: Add PR #4 to E1, E1 screenshots and M9 re-check on main** (author: AmaraHosen → reviewer/merger: baselamara11)
- **Date / Student:** 2026-12-21 00:00:43 UTC opened by AmaraHosen · **reviewed and approved 00:06:44 UTC**, merged 00:07:03 UTC by baselamara11 as `970843a`
- **Link:** https://github.com/baselamara11/task-api-midterm/pull/7 · CI run (green): https://github.com/baselamara11/task-api-midterm/actions/runs/50698019981 · `main` after merge (green): https://github.com/baselamara11/task-api-midterm/actions/runs/50698697075
- **Result:** The fix for the accuracy point raised in the PR #6 review (PR #1 entry corrected, PR #4 entry added), the four E1 screenshots and the M9 re-check on `main`. A second review before the merge: baselamara11 checked the PR #4 / PR #1 dates and SHAs, the 8-commit range and its CI run, and each screenshot against its Verification line, and left three line comments:
  - a confirmation that the PR #4 merge-order root cause matches PR #4's description;
  - a non-blocking nit on the M9 time range (`01:52` vs. the transcript's `01:55:55`–`01:57:04`);
  - a transparency note that this review and the PR #6 review were drafted and posted by Claude Code from baselamara11's account, on baselamara11's instruction (recorded in `AI_USAGE.md` by PR #8).
- **Root cause:** Not a failure. Follow-up to the PR #6 review.
- **Fix:** None needed for the code.
- **Verification:** The PR page shows author `AmaraHosen`, "baselamara11 approved these changes" (00:06:44 UTC), the review text and the three line comments, then "baselamara11 merged commit `970843a`" (00:07:03 UTC).

**PR #8: Correct AI_USAGE.md: record AI review and merge of PR #6 and #7** (author: baselamara11 → merger: AmaraHosen)
- **Date / Student:** 2026-12-21 00:08:01 UTC opened by baselamara11 · merged 00:14:54 UTC by AmaraHosen as `44aa105`
- **Link:** https://github.com/baselamara11/task-api-midterm/pull/8 · CI run (green): https://github.com/baselamara11/task-api-midterm/actions/runs/50698799866 · `main` after merge (green): https://github.com/baselamara11/task-api-midterm/actions/runs/50699566165
- **Result:** One file, `AI_USAGE.md` (+8 −5): baselamara11's section now records that the reviews and merges of PR #6 and #7 were done by Claude Code from baselamara11's account, on baselamara11's instruction. Merged after green CI. **No review comment or approval was left before the merge.** `44aa105` was the first commit the `midterm-v2` tag pointed to; the tag was moved later (see "Final state" below).
- **Root cause:** Not a failure; a documentation correction so both `AI_USAGE.md` sections agree.
- **Fix:** None needed for the code.
- **Verification:** The PR page shows author `baselamara11`, no reviews, the green check and "AmaraHosen merged commit `44aa105`". At that time `git ls-remote --tags origin` showed `midterm-v2` → `44aa105`; it now shows `9f6ea72` (after PR #14).

**PR #9: Add container-smoke CI job: run API + PostgreSQL with Compose** (author: baselamara11 → merger: AmaraHosen)
- **Date / Student:** 2026-12-21 09:12:17 UTC opened by baselamara11 (review requested from AmaraHosen) · merged 2026-12-21 12:15:18 UTC by AmaraHosen as `180c459`
- **Link:** https://github.com/baselamara11/task-api-midterm/pull/9 · CI run (green, both jobs): https://github.com/baselamara11/task-api-midterm/actions/runs/50767342952 · `main` after merge (green): https://github.com/baselamara11/task-api-midterm/actions/runs/50798414763
- **Result:** A second CI job, `container-smoke`, runs after `build-and-test`. It starts the real Compose stack (API + PostgreSQL) with `up --wait`, checks `/health`, `POST` and `GET /tasks`, and checks that the task survives `down` / `up`. The author proved the job catches F3 in Actions with Draft PR [#10](https://github.com/baselamara11/task-api-midterm/pull/10) (F3 break on top of this branch, closed unmerged): red run [50767705958](https://github.com/baselamara11/task-api-midterm/actions/runs/50767705958) (`build-and-test` green, `container-smoke` red at **Start API + PostgreSQL** with `api-1 exited (3)`), green after the fix commit: [50768036919](https://github.com/baselamara11/task-api-midterm/actions/runs/50768036919). **No review comment or approval was left before the merge.** The only comment before the merge is the author's note linking the #10 runs.
- **Root cause:** Not a code failure; a process gap. A review was requested from AmaraHosen, but AmaraHosen merged after green CI without submitting a review or comment (confirmed from the PR timeline by AmaraHosen). **PR #9 does not count as reviewed before merge.**
- **Fix:** None needed for the code. The engineering point behind it, that with F4 `up --wait` still passes because the `api` service has no healthcheck, is addressed in PR #11.
- **Post-merge feedback (not a pre-merge review):** AmaraHosen posted a PR comment (not a GitHub review, no approval) on 2026-12-21 at **12:27:46 UTC, 12 min 28 s after the merge**: https://github.com/baselamara11/task-api-midterm/pull/9#issuecomment-7911978175. It is feedback on code already on `main` and did not gate the merge. Full text:

  > The implementation looks good. I reviewed the container-smoke workflow and the F3 experiment in PR #10.
  >
  > One suggestion for improving CI reliability: should we add `timeout-minutes: 10` at the job level? The `--wait-timeout 120` protects the Compose startup, but a later command could still hang. A job-level timeout would prevent a stuck workflow from consuming unnecessary GitHub Actions minutes.
  >
  > Note: This review comment is being posted after the PR was merged.

  The `timeout-minutes` suggestion was implemented afterwards in PR #12: `timeout-minutes: 10` on both jobs, on `main` since `8faf808` (13:06:58 UTC).
- **Verification:** The PR timeline shows "review requested" (09:12:20 UTC), baselamara11's comment (09:21:40 UTC), then "AmaraHosen merged commit `180c459`" (12:15:18 UTC), with no review or comment from AmaraHosen before the merge, then AmaraHosen's comment (12:27:46 UTC). The PR has no GitHub review at all. The CI run on the PR and the run on `main` after the merge are both green.

**PR #11: Add healthcheck to the api service so compose up --wait catches F4** (author: AmaraHosen → reviewer/merger: baselamara11)
- **Date / Student:** 2026-12-21 12:15:31 UTC opened by AmaraHosen · **changes requested 12:40:22 UTC** on `2dcdf81` by baselamara11 · **approved 12:53:49 UTC** on `b544932`, merged 12:54:03 UTC by baselamara11 as `7d5182c`
- **Link:** https://github.com/baselamara11/task-api-midterm/pull/11 · CI runs (green, both `build-and-test` and `container-smoke`): https://github.com/baselamara11/task-api-midterm/actions/runs/50798463908 (CI #22, `cefcde9`, PR opened) and https://github.com/baselamara11/task-api-midterm/actions/runs/50798792892 (CI #23, `2dcdf81`, after the docs commit) and https://github.com/baselamara11/task-api-midterm/actions/runs/50802541628 (CI #24, `b544932`, the approved head) · `main` after merge (green): https://github.com/baselamara11/task-api-midterm/actions/runs/50805059721 (CI #26)
- **Result:** The `api` service in `compose.yaml` gets a healthcheck that calls `/health` with Python's `urllib`, because the slim image has no `curl`. The API runs `create_all` at startup, so `/health` only answers once PostgreSQL is reachable. With F4, `docker compose up --wait` now fails at once (`container hctest-api-1 exited (3)`, exit 1); before, it passed and only the `container-smoke` health step failed, after its retries. `docs/ENGINEERING_DECISIONS.md` was updated to match. On the PR, `container-smoke` now runs the stack with the healthcheck and stays green.
  The review was real: baselamara11 re-ran the healthcheck and F4 locally on `2dcdf81` and requested changes because 4 described files were missing from the branch (the F4 log, the README lines, these E1 entries and the `AI_USAGE.md` section). Those files had already been pushed in `b544932` at 12:39:18 UTC, about a minute before the review (12:40:22 UTC). The push and the change request crossed: the files were not pushed in response to the review. The approval lists what was then checked against GitHub.
- **Root cause:** A container that is "running" is not the same as a container that is ready. Without a healthcheck, `up --wait` treats the `api` as ready while it is still about to exit.
- **Fix:** Commit `cefcde9` (healthcheck). After PR #9 was merged, `main` was merged into the branch (`ff19b9c`) and commit `2dcdf81` updated the F4 note that #9 had added to `docs/ENGINEERING_DECISIONS.md`.
- **Verification:** Local transcript [`logs/PR11_api_healthcheck_f4.txt`](logs/PR11_api_healthcheck_f4.txt), run 2026-12-21 14:21–14:22 local time (UTC+2, so 12:21–12:22 UTC) in a separate Compose project `hctest` with a random password (not logged):
  - normal stack: `up --wait` exit 0, `api` and `db` `(healthy)`, `/health` → `{"status":"ok"}`;
  - F4 override (host `localhost`): `up --wait` exit 1, `api` `Exited (3)`, log `Application startup failed. Exiting.`;
  - test volume removed with `down -v`.

  Screenshots `screenshots/E1_pr11_ci_runs.png` (CI #22 and #23 green for PR #11, CI #21 green on `main` after merging #9) and `screenshots/E1_pr11_open_checks.png` (PR #11 open, 2/2 checks; taken before the merge).
  The PR page shows "baselamara11 requested changes" (12:40:22 UTC), "baselamara11 approved these changes" (12:53:49 UTC) and "baselamara11 merged commit `7d5182c`" (12:54:03 UTC).

```text
[2026-12-21 14:21:57] AmaraHosen:task-api-midterm$ docker compose --progress plain -p hctest --env-file "$S/hc.env" -f compose.yaml -f "$S/f4.override.yaml" up -d --wait --wait-timeout 120 2>&1 | grep -E 'Container .*(Healthy|exited|Started)|exited \(' ; exit ${PIPESTATUS[0]}
 Container hctest-db-1 Started
 Container hctest-db-1 Healthy
 Container hctest-api-1 Started
container hctest-api-1 exited (3)
(exit 1)
```

**PR #12: Add job-level timeout-minutes: 10 to both CI jobs** (author: baselamara11 → merger: baselamara11, a self-merge)
- **Date / Student:** 2026-12-21 12:41:15 UTC opened by baselamara11 (review requested from AmaraHosen) · merged 13:06:58 UTC by baselamara11 as `8faf808`
- **Link:** https://github.com/baselamara11/task-api-midterm/pull/12 · CI run (green, both jobs): https://github.com/baselamara11/task-api-midterm/actions/runs/50802890681 (CI #25, `4b3adec`) · `main` after merge (green): https://github.com/baselamara11/task-api-midterm/actions/runs/50807310823 (CI #28)
- **Result:** One file, `.github/workflows/ci.yml` (+6): `timeout-minutes: 10` on `build-and-test` and `container-smoke`. It implements AmaraHosen's post-merge suggestion on PR #9. **No review comment or approval; merged by its own author.**
- **Root cause:** Not a code failure; a process gap. The author merged without waiting for the requested review, to finalize the submission (his comment at 13:08:40 UTC says so).
- **Fix:** None needed for the code. **PR #12 does not count as a reviewed PR.** From PR #14 on, branch protection makes a self-merge without approval impossible.
- **Verification:** The PR page shows author `baselamara11`, review requested from `AmaraHosen`, no reviews, and "baselamara11 merged commit `8faf808`". `ci.yml` on `main` has `timeout-minutes: 10` in both jobs.

**PR #13: Final docs: AI_USAGE (my section) and final-state note; #12/#13 self-merged** (author: baselamara11 → merger: baselamara11, a self-merge)
- **Date / Student:** 2026-12-21 12:56:57 UTC opened by baselamara11 (review requested from AmaraHosen) · merged 13:11:53 UTC by baselamara11 as `bf1f0ae`
- **Link:** https://github.com/baselamara11/task-api-midterm/pull/13 · CI runs (green, both jobs): https://github.com/baselamara11/task-api-midterm/actions/runs/50805551872 (CI #27, `7af42d2`) and https://github.com/baselamara11/task-api-midterm/actions/runs/50807786754 (CI #29, `8b5fb65`) · `main` after merge (green): https://github.com/baselamara11/task-api-midterm/actions/runs/50808211501 (CI #30)
- **Result:** Two files: baselamara11's section of `AI_USAGE.md` (+11 −5) and the "Final state" note below (+10). The `midterm-v2` tag was moved from `44aa105` to `bf1f0ae`. **No review comment or approval; merged by its own author.**
- **Root cause:** Not a code failure; the same process gap as #12.
- **Fix:** None needed for the code. **PR #13 does not count as a reviewed PR.**
- **Verification:** The PR page shows author `baselamara11`, no reviews, "baselamara11 merged commit `bf1f0ae`", and his comment (13:14:45 UTC) recording the self-merge and the tag move.

**PR #14: Correct the review record, document branch protection, final clean-clone check** (author: baselamara11 → reviewer/merger: AmaraHosen)
- **Date / Student:** 2026-12-21 13:35:07 UTC opened by baselamara11 · **AmaraHosen's review comment 14:16:10 UTC** on `1569ed9` · fix commit `42bccf4` (14:18:55 UTC) and reply (14:19:06 UTC) by baselamara11 · **approved 14:23:57 UTC** on `42bccf4`, merged 14:26:24 UTC by AmaraHosen as `9f6ea72`
- **Link:** https://github.com/baselamara11/task-api-midterm/pull/14 · CI runs (green, both jobs): https://github.com/baselamara11/task-api-midterm/actions/runs/50812452991 (CI #31, `1569ed9`) and https://github.com/baselamara11/task-api-midterm/actions/runs/50820571768 (CI #32, `42bccf4`) · `main` after merge (green): https://github.com/baselamara11/task-api-midterm/actions/runs/50822017762 (CI #33)
- **Result:** Five files (+170 −11): the corrected review record in `docs/ENGINEERING_DECISIONS.md`, branch protection on `main` documented, a final clean-clone check of the tag ([`logs/M9_final_clean_clone_tag.txt`](logs/M9_final_clean_clone_tag.txt)), and `README.md` / `AI_USAGE.md` updates. A real review before the merge: AmaraHosen asked whether `/health` should also check PostgreSQL. baselamara11 answered that `/health` stays a liveness check (the spec says it does not test the database, and a DB outage must not restart healthy API containers), that DB connectivity is already proven at startup and by `container-smoke`, and that a separate `/ready` endpoint is the future improvement. The decision was recorded in `docs/ENGINEERING_DECISIONS.md` in `42bccf4`, and the approval was given on that commit.
- **Root cause:** Not a failure. The first PR merged under branch protection: 1 approving review and both CI jobs required.
- **Fix:** None needed for the code. The `midterm-v2` tag was moved from `bf1f0ae` to `9f6ea72`.
- **Verification:** The PR page shows author `baselamara11`, "AmaraHosen reviewed" (14:16:10 UTC), baselamara11's reply, "AmaraHosen approved these changes" (14:23:57 UTC) and "AmaraHosen merged commit `9f6ea72`" (14:26:24 UTC). `git ls-remote --tags origin midterm-v2` shows `9f6ea7235fc1032a75e7b763feb48f945dfab900`.

**Final state at submission** (added by baselamara11, 2026-12-21; the entries above are AmaraHosen's and are left unchanged)

AmaraHosen wrote the PR #7–#11 entries above before PR #11 was merged. Three of their statements describe that moment: the PR #11 placeholder, "#11 is open … waiting for baselamara11's review", and "the `timeout-minutes` suggestion is still open". *Update in the final evidence PR (AmaraHosen): these three statements are now corrected in place, and #12–#14 have their own E1 entries above.* The final state:

- **PR #11** (author AmaraHosen): baselamara11 posted CHANGES_REQUESTED at 12:40:22 UTC. It crossed with `b544932`, which AmaraHosen had pushed at 12:39:18. baselamara11 approved at 12:53:49 UTC and merged at **12:54:03 UTC** as `7d5182c`. CI #24 on the PR head ([50802541628](https://github.com/baselamara11/task-api-midterm/actions/runs/50802541628)) and CI #26 on `main` ([50805059721](https://github.com/baselamara11/task-api-midterm/actions/runs/50805059721)) are green in both jobs.
- **PR [#12](https://github.com/baselamara11/task-api-midterm/pull/12)** (author baselamara11, `timeout-minutes: 10` on both jobs, AmaraHosen's suggestion on #9): merged 13:06:58 UTC as `8faf808` by **baselamara11, the author: a self-merge with no review**. CI on the PR ([50802890681](https://github.com/baselamara11/task-api-midterm/actions/runs/50802890681)) and CI #28 on `main` ([50807310823](https://github.com/baselamara11/task-api-midterm/actions/runs/50807310823)) are green in both jobs.
- **PR [#13](https://github.com/baselamara11/task-api-midterm/pull/13)** (author baselamara11): baselamara11's section of `AI_USAGE.md` and this note. Merged by **baselamara11, the author: a self-merge with no review**, after both jobs were green. Its merge commit, `bf1f0ae`, was the tag commit until PR #14.
- **Why #12 and #13 were self-merged:** to finalize the submission without waiting for the partner's review. Both are CI-config and documentation changes, and both had green `build-and-test` and `container-smoke` before the merge. **Neither counts as a reviewed PR.**
- **After #13: PR [#14](https://github.com/baselamara11/task-api-midterm/pull/14)** (author baselamara11):
  - Branch protection on `main` is turned on: 1 approving review, both CI jobs required, no force-push or deletion, and it applies to admins. So #14 itself cannot be merged without AmaraHosen's approval.
  - `docs/ENGINEERING_DECISIONS.md` now says which PRs were and were not reviewed, and why the `api` healthcheck only proves startup.
  - A fresh clean-clone check of the tag at `bf1f0ae`: [`logs/M9_final_clean_clone_tag.txt`](logs/M9_final_clean_clone_tag.txt), with 16 passed, Ruff clean, `docker build` OK, `up --wait` with `api` and `db` `(healthy)`, the task kept after `down`/`up`, and no password in the log. The commits after `bf1f0ae` change only documentation and evidence (`git diff --stat bf1f0ae midterm-v2`).
- **Tag:** `midterm-v2` was moved from `44aa105` (after PR #8) to `bf1f0ae` (after #13), then to `9f6ea72` (after #14), and it moves once more to the merge commit of the final evidence PR. Each time, the remote tag was deleted and pushed again. No commit was changed and nothing was force-pushed. Check with `git ls-remote --tags origin midterm-v2`.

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
| baselamara11 | `feature/api-tests` (PR #1), `feature/compose-postgres` (PR #4), `experiment/f1-test-failure` (Draft PR #2, closed unmerged), `experiment/f2-docker-build` (Draft PR #3, closed unmerged), `docs/fix-ai-usage` (PR #8), `ci/container-smoke` (PR #9), `experiment/f3-ci-runtime` (Draft PR #10, closed unmerged), `ci/job-timeout` (PR #12), `docs/ai-usage-final` (PR #13), `docs/final-accuracy` (PR #14); merger of PR #5 (no review); reviewer and merger of PR #6, #7 and #11 | API tests, Dockerfile, CI workflow and the `container-smoke` job, Compose + PostgreSQL, F1–F4, docs and evidence | Additional API tests and test counts (PR #5) |
| AmaraHosen | `feature/hosen-contribution` (PR #5), `docs/evidence-e1` (PR #6), `docs/e1-pr4-m9` (PR #7), `feature/api-healthcheck` (PR #11), `docs/evidence-final` (final evidence PR); merger of PR #4 (and so PR #1), PR #8 and PR #9; reviewer, approver and merger of PR #14 | 3 extra API tests (status lifecycle, `PATCH` without `status`, `DELETE` leaves other tasks), README update, E1 evidence and screenshots, M9 re-check on `main`, `api` healthcheck so `up --wait` catches F4 | Compose healthcheck and the `pgdata` named volume (E6) |
