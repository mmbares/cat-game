# Art review gate

Run this for each new paint or feedback revision. Keep the record and private evidence in the review workspace, not in the public build. Re-review after any change to the inspected assets. The checklist is a human/agent visual inspection, not an automated art-quality score.

## Before and after evidence

Record the baseline commit/path/region, reference status, intended change and protected geometry. For each criterion below use `pass`, `fail` or `blocked`, with a concrete reason and evidence path(s) relative to the record. Provide a full scene comparison, actual assembled gameplay screenshot, native/zoomed comparison including surroundings, and a changed-region/diff report. Include exact source and generated asset hashes; compare geometry and unaffected levels with baseline.

| Record key | Required review |
|---|---|
| baseline | Verified user-approved reference, source ref/path and exact crop/region recorded. |
| style | Materials, palette, texture size, edge sharpness, shading and detail match approved peers; no flat or pasted-in objects. |
| projection | Measure comparable depth-edge rise/run, confirm parallel structural axes, scale, supports and world coordinates. |
| lighting | Directional/ambient/reflected light, cast/contact shadows and material-specific highlights match the surrounding scene; no post-light painting of unlit objects, no artificial reset of gain. |
| integration | Patterns cross joins correctly, solid forms do not clip, foreground masks match, no floating objects or stray pixels. |
| gameplay_view | Actual assembled game at normal play size including cat, sprites and masks; check moving/knocked objects and landing/obstruction. |
| scope | Before/after difference localized to approved change and justified related shadows; protected geometry, anchors and unrelated levels unchanged. |
| cross_level | Inspect analogous issue in other built levels; record findings and avoid unrelated edits without scope approval. |
| reproducibility | Regenerate from source twice and compare exact output hashes, including lighting maps and foreground/sprite layers. |
| level_check | Run node check/check.js for the affected level(s); inspect output. |
| browser_check | Run python3 check/browser.py for the affected level(s); inspect output. Browser unavailable is blocked, not pass. |
| build | Rebuild standalone and complete game; verify preservation of unrelated levels. |

## Review record

Use this JSON structure (add every required key from the table; do not copy example statuses without inspecting):

```json
{
  "level": "level1",
  "baseline_ref": "verified commit or approved version",
  "change": "specific feedback edits and affected coordinates",
  "artifacts": {"path/to/current-asset.png": "sha256 digest"},
  "criteria": {
    "baseline": {"status": "blocked", "note": "master region not yet confirmed", "evidence": ["reference-notes.md"]}
  }
}
```

Paths are relative to the JSON file directory; absolute paths and escapes outside it are rejected. Include the rendered background, light map, foreground/sprite output and build artifacts that were actually reviewed, as applicable. Use the standard SHA-256 tool or Python hashlib to produce hashes. Evidence should be substantive (not empty files). Include separate logs for level/browser checks and repeat-build verification.

Run `python3 check/art-review.py path/to/review.json`. Nonzero exit means the record is incomplete, blocked, failed or has stale artifact hashes. Do not change statuses to make the script pass. Its success verifies record mechanics and artifact freshness only; it cannot tell whether visual judgments are accurate. User approval is independent of the gate and needed before a commit/publish. If blocked, share a draft with the blocker listed, not finished work.
