# Level 1 and Level 2 art consolidation

Source branch: `chatgpt/breakfast-light`, commit `d1cda1d9a73bbb4697ecafaf5add48d148a2776d`. Integration baseline: main `ea4a17d6dbd2d1b33ca0e537eb27134863ad4ddc`. Matt explicitly selected the currently playable branch art as-is, retaining unfinished contextual candidates as WIP and authorizing main/Pages deployment after technical validation. This is task-specific acceptance of the playable assets, not approval of the unfinished contextual revisions or a global style master.

## Runtime and source handoff

- Breakfast time: `level1/home.png`, `near.png`, `sheet.png` and `check/light/level1.png`; `art/breakfast*.js` and corresponding art atlases/template are the registered source. `level1/game.js` includes the branch's dust, fragment, prop lighting and toaster rendering; `level1/level.js` adds visual daylight metadata only.
- Out the window: `level2/yard.png`, `sheet.png`, `sprites.js` and `check/light/level2.png`; `art/window*.js` and atlases are registered source; runtime uses the branch's peg sprite and existing collectible placements.
- Shared playable-cat sprites, occupied box strips and `art/coat.js`, `art/catsheet.py` and `play/build.py` are included. Mobile touch, Watch a run, offline PWA, and Claude standalone packing changes from main are retained. Current art workflow from PR #17 remains authoritative.
- `art/mood.py` dispatches to registered Node scene painters for Levels 1/2; `art/near.py page` avoids overwriting the new Level 1 mask when refreshing rooftop art. See [painter commands](../../art/README.md).
- [Level 2 contextual checkpoint](../../art/wip/level2-context/README.md) contains the three inactive, project-derived crop candidates, source registration and remaining defects. They must not be referenced by the current runtime or automatically published into the game. No personal/reference photographs are included.

## Outstanding review work (not resolved by consolidation)

Level 1: inspect the kitchen trim, breakfast bar, fittings, seating, hood, jars, plate rack, backsplash/rug and original light/contrast, including visual obstruction and mask consistency. Level 2: inspect window reveals, glazing, contiguous fence, clothesline, grass contact, scale, grill shelf, hose, butterflies and collectible placement. The contextual candidates remain unintegrated. For further edits follow the [painting guide](../../art/PAINTING-GUIDE.md), re-establish approved source and style scope, and do not treat this release acceptance as an independent visual-quality pass. The technical checks and source regeneration observations are documented in the integration PR; pinned Claude artifact publication remains separate per README.
