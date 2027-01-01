# Development, validation and handoff

This is the task-specific companion to [AGENTS.md](../AGENTS.md). Do not duplicate standing rules in issue descriptions. Keep GitHub the durable handoff; only use verified private evidence.

## Preflight and task status

Record the issue (or direct request), current main/instruction SHA, working branch and HEAD, exact approved baseline, scope/non-goals, expected changed paths, dependencies, owner, and separate approval status. Check open related issues/PRs and branch diffs; escalate conflicts instead of overwriting. If the repository, game plan, reference or tool is unavailable, identify what can safely continue and what is blocked. A review-only task does not require a working branch or a new issue.

Use this progression: **preflight → approved scope → implement → validate → review → owner acceptance → approved integration**. If blocked or failing, return to the relevant stage; do not advance automatically. For multi-session work, update the issue or PR handoff with current commit/branch, accepted decisions, rejected approaches, command/result evidence, remaining work and next action. A handoff must stand alone without chat history.

## Development tasks

Read affected level definitions, `game.js`, `engine.js`, rules and build logic as relevant. There are intentional old/new engine versions and duplicated shared files; see [README](../README.md) for version groups. Check all copies when fixing shared behavior, including touch, replay, weather and occlusion. Do not introduce unrelated mechanics or refactor more than the approved scope. Add a regression test when fixing a reproducible defect; preserve saves and existing controls.

## Validation matrix

From the repository root, install requirements and the browsers if needed:
```sh
python -m pip install -r requirements.txt
python -m playwright install chromium webkit
```
CI uses Python 3.12 and Node 22; on a fresh Linux CI-like host use `--with-deps` if permitted. Do not claim installed browsers if absent.

| Change | Required validation |
|---|---|
| Level geometry / artwork / movement | `node check/check.js <folder>`, `python check/browser.py <folder>`, `python play/build.py`; inspect actual standalone and packed game. For art use [art review protocol](art-review-checklist.md), or [small art fixes](small-art-fixes.md) if the fix qualifies. |
| Shared engine/input/occlusion | Same checks across all affected version-group levels; `python check/published.py`, `node check/touch.js` when input affected |
| Packaging/menu/progress | `python play/build.py`, `python check/menu.py`; add regression tests |
| PWA/mobile | `python play/build.py`, `python play/pages.py`, `python check/mobile.py`, relevant touch/menu checks |
| Checker logic | `node check/check.js --self-test` plus affected checks |
| Art review tooling | `python check/test_art_workflow.py` |
| Documentation only | Verify paths/links, template syntax and compatibility; run PR CI |

Use full checks for final review; `--quick` is preliminary only. Record commands, exit status, actual output, and disposition of each LOOK advisory. A green CI run validates code, not visual quality or user acceptance. CI is required before approved integration; the existing CI validates every level in `play/build.py`, not every unfinished blockout.

## CI-first validation handoff (proposed)

For PRs, prefer GitHub Actions for repeatable level checks, browser checks, packaging and summary output. The PR workflow selects affected playable levels conservatively from the base-to-head diff: changes under one level validate that level; shared art, engine, play, check or unknown executable changes validate all playable levels; documentation-only changes skip the additional targeted level/browser loop. The existing menu, mobile, published-game and art-tool checks still run. A passing check does not replace visual inspection or owner acceptance.

AI responsibilities: inspect the assembled result at normal gameplay size, diagnose visual issues, capture an approved scope and baseline before editing, and review CI failures. Do not repeatedly run identical local full suites while iterating. For final handoff link the CI run and report any blocked checks, LOOK advisories and outstanding artistic judgments. GitHub Actions may run deterministic comparisons only when the necessary approved masks and baselines are available; do not upload private reference images or review records to public CI.

The initial CI handoff intentionally does **not** automate the private art-review record, owner approval, or a pixel-scope check without a preapproved scope. Those remain required under the applicable art procedure. Do not describe them as CI-verified.

## Release and approvals

Changes Matt asks for go into a PR by default, without a separate approval to commit, push or open it; keep each PR to its request. Do not merge or deploy a review PR. Once the owner approves integration, merging to main automatically makes the Pages build eligible for deployment after green CI; if deployment must remain separate, stop and ask the owner to configure that gate. For the pinned Claude artifact, follow [README](../README.md) and [mobile deployment](mobile-deployment.md) from a clean main revision, passing the live artifact version; no duplicate artifact. Matt's OK to merge covers this update too, so do it once CI on main is green, without asking again. A merge that changes nothing in the packed game, such as documentation, needs no update. If access is missing, report the pending publication and provide the validated build location.
