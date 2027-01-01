# Cat Game: shared AI instructions

These are the repository-wide instructions for Claude and ChatGPT. Matt owns design decisions and all publication approvals. Claude primarily designs levels and gameplay; ChatGPT primarily paints and reviews art. Keep the browser-based game, keyboard/controller/touch controls, approved layout, and the pinned Claude artifact workflow.

## Start every task (including a resumed or cold thread)

1. Read this file from **current `main`**, even if working on an older task branch. Record the main SHA, instruction SHA and working branch/HEAD. If they differ, use current main's rules plus approved task-specific decisions; stop on conflicts. Do not reset, delete or replace parallel work. If working through an API/connector, explicitly fetch the files; do not assume automatic instruction loading.
2. Read the assigned GitHub issue, linked decisions/PR and relevant source at the approved commit. If no issue is specified, find an existing matching one; for a direct request, record scope in the task/PR and ask before creating public issues when unclear. Read-only requests do not need an issue or branch. Never fabricate missing decisions.
3. Identify scope, non-goals, baseline, approvals, overlapping branches and tool capabilities. Follow the routing table below. Confirm any missing decision that would change scope, geometry or release behavior before editing. A blocked prerequisite is not a pass.
4. For edits, use a separate task branch (`chatgpt/<task>` for ChatGPT, distinct Claude branch for Claude). Refresh remote state before integration; preserve uncommitted work. Do not write directly to main. Re-read this startup checklist after context loss.
5. Briefly record preflight results, execute only the requested task, validate, and record the exact commands/results, candidate ref, evidence and remaining work in issue/PR handoff. For review-only work, return the results without changing files; never invent confirmations or persist private data in GitHub.

## Load only the applicable workflow

| Task | Required reading beyond this file |
|---|---|
| Level design / gameplay | [Level design](docs/level-design.md), [environmental art direction](docs/environment-art-direction.md), [development](docs/development-workflow.md), relevant level rules and current approved game plan |
| New layout, new move or movement retune | The level design row above, and the [design checks](docs/design-checks.md) |
| Playtest (planning one or using its results) | [Playtesting](docs/playtesting.md), and [level design](docs/level-design.md) if the layout may change |
| Painting / visual defect | [Art workflow](art/PAINTING-GUIDE.md), [reference register](docs/art-reference-register.md), [environmental art direction](docs/environment-art-direction.md) when planning or revising environments, [art review protocol](docs/art-review-checklist.md), relevant painter commands in [art README](art/README.md) |
| Small art fix (one object or area, nothing else changes) | [Small art fixes](docs/small-art-fixes.md) instead of the art review protocol, and the matching command in [art README](art/README.md) |
| Technical defect / feature | [Development workflow](docs/development-workflow.md), relevant code and [test guide](check/README.md) |
| Review / release / documentation | [Development workflow](docs/development-workflow.md); for releases also [README](README.md) and [mobile deployment](docs/mobile-deployment.md) |

For design work, the [approved game plan](https://claude.ai/artifact/1EveYW9Wvnd6idGLd6JCCH) (level design guide, level plan, home objects and places tabs) remains authoritative; update it when Matt makes a design decision. If inaccessible, disclose that and use only verified approved material; stop before inventing missing requirements. Code and the approved issue determine implementation, not an unverified chat memory.

## Non-negotiable boundaries

- Build believable rooms before routes; block out before painting and wait for layout approval. Do not change approved mechanics, geometry, camera/cat scale, collisions, sprite anchors, collectible behavior or windows in art-only work. Keep bounce stripes red/cream only; see [design rules](docs/level-design.md) for the complete approved constraints.
- For visual changes, preserve original artistic lighting, projection and finish; inspect assembled gameplay, compare to reference and run the art review protocol, or the [small art fixes](docs/small-art-fixes.md) steps when the fix qualifies. Do not treat a successful gameplay check, a complete record, or a candidate reference as visual approval.
- Run the relevant level and browser checks after every level change; rebuild standalone level and packed game. Never disable tests, alter lighting metadata to hide defects, or claim skipped/blocked tests passed.
- Keep personal photos, research imagery, private evidence, credentials and temporary output out of the public repository, issues, PRs, and public CI artifacts. The owner explicitly requested only the five supplied environmental inspiration illustrations U01-U05 be included in [the documentation-only collection](docs/art-inspiration/urban/README.md); this is a scoped exception, not approval to publish other reference imagery. Preserve provenance/watermarks and keep the collection out of all runtime assets, releases, packed game and Pages. Do not commit `out/`.
- Every change Matt asks for becomes a pull request by default: commit it to the task branch, push it and open or update the PR without asking first, and leave nothing only on a local machine. Keep unrelated changes out of it. Merging always needs Matt's explicit OK. Review-only work never authorizes a change, merge or deployment. Merging into main triggers the existing Pages deployment after successful CI; approval to merge must acknowledge that. Matt's OK to merge also covers updating the pinned Claude artifact from clean main afterwards; do not ask again. If you cannot update it, say the update is pending. Never publish from a task branch.
- Report actual limitations, assumptions, decisions made without direction, and unresolved defects. Never label work finished without applicable checks and owner acceptance.

## Efficient execution

Follow [AI efficiency policy](docs/ai-efficiency-policy.md) for task classification, model/effort routing, context reuse, targeted iteration, final validation, failure triage and scope escalation. This policy never overrides required checks or approval gates. For small retouches use the short art-fix route; shared sprite/renderer work is not a small retouch.

## Handoff and usage

Use the issue template and PR checklist even when creating issues/PRs through an API. Record approval and evidence explicitly; keep private evidence in an authorized, durable private location, not signed URLs or temporary paths in public GitHub. For interrupted work, record exact ref and next step so another thread can resume. Prefer narrow, task-specific context; use low effort for routine checks, medium for scoped implementation, higher for hard design/regressions. Honor user-selected models and disclose when a preferred model or capability is unavailable; do not claim a model switch you cannot perform.
