# Art reference register

Three baselines are different and must be recorded independently:

| Baseline | Meaning |
|---|---|
| Gameplay | Approved layout/geometry, collision coordinates, route and anchors (may be a blockout commit). |
| Revision | Exact scene/asset version being corrected; used for before/after and protected pixels. |
| Style | Approved material, projection, texture and lighting examples for this task; may be from another level. |

A current branch or newest generated file is not automatically approved. A task-specific approval in an issue or other owner-accessible decision can establish a baseline without waiting for a global style master. Record each reference as a commit, repository-relative path, SHA-256 of the Git blob, native pixel rectangle (whole image only if appropriate), purpose, destination and owner approval locator. Use the scene-specific mood, not fixed color values copied from a different room. A provisional comparison can support exploration but never satisfy final acceptance. If missing, report blocked, do not mark pass.

## Initial candidate references (not approved global masters)

The recovered pre-kitchen Breakfast time image, commit `1e824a6b919f65642e6f8e249c5e5bd541adde74`, path `level1/home.png`, is a candidate only. Verify the Git blob and choose a crop and approval before final review. Recent kitchen/plate candidates are not approved style masters. Level 2 and rooftop references may be approved for specific settings.

| Material | Candidate area | Compare |
|---|---|---|
| Timber/cabinetry | Dining table, buffet, unmodified cabinetry | Grain, relief, edges and hardware |
| Metal | Original stove and neighboring fixtures | Highlight, reflection and seams |
| Ceramic/glass | Existing cups/crockery, not revised rack | Glaze, translucency and scale |
| Cloth/joinery | Couch/dining furniture | Folds, silhouette, shadow/contact |
| Architecture | Existing window reveals, unmodified wall/floor | Projection, opening thickness, repeat pitch |
| Light | Unmodified window-lit and shaded areas | Direction, softness, reflected light |

## External environmental inspiration (not a baseline)

The [environmental art direction guide](environment-art-direction.md) indexes five owner-supplied urban illustrations by ID (U01-U05). They inform visual direction, architecture, atmosphere and composition, not final acceptance, asset reuse or approved layout. Original images are included at the owner’s specific direction in the [urban inspiration collection](art-inspiration/urban/README.md), with exact hashes and visible provenance marks retained. The owner described them as publicly available; authorship, original source URLs and redistribution license have not been independently verified. This is a documentation-only exception; keep other references and review evidence private.

Use only verified project-owned game art for style; real-world photos may inform construction only, remain private and never enter the public repo. For a new reference, store the approval locator and exact hash/crop in the issue or private review record, then add an approved master here only with owner permission. Do not assume every agent can retrieve private context; include a stable authorized locator and mark evidence unavailable when necessary.
