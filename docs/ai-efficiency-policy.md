# Efficient AI task execution

This policy applies to ChatGPT and Claude. It reduces repeated reasoning and tool work without weakening visual quality, safety, required checks, owner approvals or release gates. Follow AGENTS.md and the task-specific procedures when they impose stricter requirements.

## Classify before work

- **Small retouch:** One object or local area, unchanged geometry, lighting, anchors and mechanics. Use docs/small-art-fixes.md.
- **Object/region redesign:** Substantial repaint or connected objects, changed lighting/shadows or multiple assets. Use docs/art-review-checklist.md.
- **Full level repaint:** Whole environment and animated objects. Use full art review.
- **Shared renderer/sprites/engine:** Check every affected consumer and version group; use development-workflow.md and art review where relevant.

Record classification, exact scope, affected paths and escalation triggers in the task handoff. Do not classify a shared cat sprite change as a one-object retouch.

## Reasoning and context budget

1. Fetch AGENTS.md from current main at task start and the required task-specific sources. Record their revision. Reuse that verified material for the remainder of the task while the revision remains unchanged; do not repeatedly fetch the same unchanged files. Re-read after context loss or relevant upstream changes.
2. Inspect only the affected source, renderer, baseline and dependencies first. Expand outward when a concrete dependency or recurrent defect requires it. Do not repeatedly inspect all levels without cause.
3. Prefer low effort for repository navigation, status checks, scripted comparisons, mechanical edits and routine validation; medium for scoped implementation; higher effort/Astra for difficult art judgment, unfamiliar geometry, lighting integration and unresolved regressions. Honor user-selected models. A tool/model switch is not guaranteed: never claim one unless available and actually used.
4. Use deterministic scripts for repeatable painting, comparisons, tests and packaging. Avoid using high-reasoning passes to interpret identical output repeatedly.
5. Preserve a compact durable handoff: main/instruction SHA, branch/head, target files, baseline, approved scope, exact commands/results, visual evidence, failures, and next action. Reuse it across sessions rather than reconstructing from chat.

## Test once per final candidate, target during iteration

- During iteration run focused renders, scope diffs, native crops and affected checks as appropriate. Cache/reuse unchanged results and don't rerun identical commands against identical inputs without a documented reason.
- After the **last content change**, run every required full target-level checker/browser test, inspect actual standalone and packed gameplay, rebuild the packed game, and complete the applicable small-fix or full art review. A later content change invalidates relevant checks and requires rerunning them. CI remains mandatory before integration.
- For shared sprites/renderers, validate all affected consumers, not merely the screenshot level. Do not omit required tests to conserve usage.
- If a test fails, compare against the exact task baseline before attributing it to the patch. Record the command, failure and baseline disposition. Do not repeatedly rerun an unchanged flaky test without a new hypothesis or changed condition. A baseline failure is **not a pass**; report it as an integration blocker where applicable.
- Do not perform unrelated fixes under the guise of making a retouch pass. Report separately and ask before expanding scope.

## Escalation and stopping rules

Stop and tell the owner before expanding scope when: (a) a small retouch needs changes to additional objects, geometry, light or shared rendering; (b) two focused attempts have not corrected the same defect; (c) validation exposes an unrelated blocker requiring substantial investigation; or (d) a planned narrow task turns into a full repaint/refactor. Explain the cause, estimated additional work, and options. This is a scope checkpoint, not permission to skip mandatory checks.

Once the scoped change is visually reviewed and required checks have passed, stop iterating. Prepare the PR and concise handoff. Do not run further exploratory passes without a concrete defect.

## PR evidence

Include classification, model/effort used where verifiable, changed source and regenerated assets, before/after/in-game evidence, scope check, final checker/browser/build results, baseline-only failures, cross-level findings and any escalation. Never invent token usage, test results, model switching or owner approval. Keep private evidence out of the public repo.
