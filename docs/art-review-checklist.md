# Art review protocol

This gate is required for every visual change, except a [small art fix](small-art-fixes.md) that meets every line of that page's test. It verifies objective evidence in the actual candidate checkout; no script can decide whether art is beautiful or whether the owner approves. A blocked check or unresolved visual defect is not ready for acceptance.

## Scope and stage gates

| Scope | Preflight / painting | Scope validation |
|---|---|---|
| Local correction | Keep existing design; reuse verified reference, no new research unless needed. | Lock binary native-coordinate masks before editing, including authorized shadows only. Zero changes to protected pixels; unaffected layers byte-identical. |
| Region/object redesign | Research affected construction, measure projection, register complete solids and adjoining geometry, match surrounding materials. | Lock masks for changed images, or obtain explicit whole-asset replacement approval; preserve unrelated assets. |
| Full level painting | Approved blockout, research each distinct place, placement inventory, coherent geometry/materials and lighting. | Approved changed paths only, exact gameplay baseline protection and review entire scene. |

1. **Preflight:** record current main/instructions, issue, working SHA, tool access, task-base commit, approved gameplay/revision/style refs (see [reference register](art-reference-register.md)), scope/non-goals, expected changed paths, protected assets and existing defects. Capture original gameplay and native detail. For local/region work lock masks, record mask SHA-256 and approval/plan locator **before** editing. Never create masks from the resulting diff and call them pre-approved. Missing required evidence blocks acceptance.
2. **Plan:** inspect [painter commands](../art/README.md), original source and layers. Match local geometry, pattern origin, lighting, materials and masks; identify exact edited source and regenerated output. Get approval for scope expansion and geometry exceptions.
3. **Implement:** follow [painting guide](../art/PAINTING-GUIDE.md); do not paint unlit geometry over finished art or change lighting metadata to hide defects. Capture two complete generation sequences using the same commands/env; compare output hashes. Inspect unrelated changes.
4. **Validate:** full scene, actual assembled gameplay at normal size including cat/moving objects/masks, native before/after crop and targeted zoom. Assess each criterion below, inspect the same failure mode across relevant built levels, run full level/browser checks and rebuild whole game. Resolve issues before accepting. Capture actual commands/results and LOOK dispositions; quick checks alone are not final.
5. **Handoff:** validate the record against the exact candidate checkout. Report evidence, unresolved defects and explicit approval. If blocked/failing, keep draft. Recheck after a changed candidate. Open the PR by default, but no merge or publication to the pinned artifact without Matt's OK.

## Required judgments (record pass, fail, or blocked with reason and evidence)

| Key | Inspect / prove |
|---|---|
| baseline | Approved gameplay/revision/style commits, paths, crop and approval locators. |
| style | Palette, grain, texture size, edge softness, shading and material detail match verified peers; no flat patch. |
| projection | Comparable depth-edge rise/run, coherent closed solids, shared edges, scale, occlusion, ground contact and landing alignment. |
| lighting | Directional/ambient/reflected light, cast/contact shadows, material highlights; no double-lighting, post-light unlit edits or reset gain. |
| integration | Repeat origin/pitch and hidden continuation; trim, fixtures, no ghost outlines, floating parts, clipping or stale passes; consistent masks. |
| gameplay_view | Actual assembled game with moving/knocked objects, cat on both sides and landing/obstruction; sprite anchors consistent. |
| scope | Approved changed paths, compare masks and geometry against Git baseline; protected layers byte-identical. |
| cross_level | Check analogous defects across built levels; report findings without unrelated edits. |
| reproducibility | Two complete generation sequences match candidate output hashes, including lighting and foreground/sprite layers. |
| level_check | Full checker on target level; account for LOOK advisories. |
| browser_check | Actual browser test on target level; unavailable is blocked. |
| build | Packed build and standalone game verified, unrelated levels preserved. |

## Private evidence capture and record

Use a Git checkout and Python 3.12 (Pillow). Keep evidence in a private workspace outside the repo or ignored `review-private/`, not public Actions artifacts. Store durable evidence privately and provide an authorized locator. Never expose private reference photos or credential-bearing URLs in public GitHub. The owner-specified five external inspiration illustrations in [the documentation collection](art-inspiration/urban/README.md) are not private review evidence or acceptable style baselines.

Copy [the record template](art-review-record.json) into the private review directory; fill placeholders with actual evidence. No status starts as pass. Record SHA-256 of the actual revision Git blobs in refs.revision.assets, including every masked original. The review checks actual Git baseline, candidate HEAD/changed paths/asset hashes, valid distinct screenshots, expected commands, masks, protected level data and repeat renders. It cannot independently verify owner decisions, visual judgment, mask approval timing, screenshot provenance or fabricated logs. Inspect these separately. Evidence paths are relative to the record; repo paths relative to checkout.

### Example commands (Level 1)

Replace BASE with the full starting commit SHA, not necessarily the historical art revision, and use the actual level-specific painter commands and assets. Record mask hashes before editing. From repo root:

```sh
BASE=<full-task-base-sha>
R=review-private/issue-25
mkdir -p "$R"
python check/art-evidence.py run --base "$BASE" --asset level1/home.png --asset level1/near.png --asset level1/sheet.png --asset check/light/level1.png --out "$R/render-1.json" -- python art/mood.py level1
python check/art-evidence.py run --base "$BASE" --asset level1/home.png --asset level1/near.png --asset level1/sheet.png --asset check/light/level1.png --out "$R/render-2.json" -- python art/mood.py level1
python check/art-evidence.py run --base "$BASE" --out "$R/level.json" -- node check/check.js level1
python check/art-evidence.py run --base "$BASE" --out "$R/browser.json" -- python check/browser.py level1
python check/art-evidence.py run --base "$BASE" --asset 'out/Cat game.html' --out "$R/build.json" -- python play/build.py
python check/art-evidence.py snapshot --base "$BASE" --asset level1/home.png --asset level1/near.png --asset level1/sheet.png --asset check/light/level1.png --asset 'out/Cat game.html' --out "$R/candidate.json"
```

If multiple painter commands are needed, capture each in sequence with unique filenames; list them in each repeat_builds run and capture all output assets on the final command. Set the documented painter environment (CANVAS, LEFT, TREE) as needed. Capture the candidate manifest including every target-level PNG, applicable light map, any changed PNG elsewhere and packed build; copy the manifest object into candidate. Capture full before/after scene, actual gameplay and native before/after detail as five distinct PNGs; add geometry overlays as appropriate. Hash **every** referenced evidence file, including masks, command logs and images, into evidence_hashes using SHA-256. A painter PNG alone is not a gameplay screenshot.

For pixel scope preview run `python check/art-scope.py before.png after.png --mask allowed.png`; white allowed, black protected. The record recomputes mask containment against the actual Git revision and current asset. For protected assets use --identical for pixels and SHA-256 for bytes. For region whole-asset replacement, record explicit owner approval per asset. For a legitimate geometry change, record exact approval and reason; the reviewer verifies actual geometry effects.

Finally run `python check/art-review.py "$R/review.json" --repo .`. Nonzero blocks final acceptance. Pass is mechanical verification, not artistic approval. Re-run checks after content changes; after an identical-content commit, refresh candidate manifest/head, rebuild and capture packed-build hash and review that revision. For multiple levels use one record per level with same scoped candidate; CI runs synthetic tool tests, not private records. See [development matrix](development-workflow.md) for other regressions.
