# Code every level shares

Change shared code here, never in a level. Each level keeps its own copy, so its page opens with a double-click and the packed game is built as before. A script makes the copies.

## Make a shared fix

1. Change the file in this folder. A fix to movement that both engines need goes into both `engine-` files.
2. `node shared/sync.js --write` copies it into every level that uses it. Commit those files too.
3. Push. GitHub checks every level, and fails if any copy is different.

If somebody changed a level's own copy, step 2 stops and names it. Move the change here if it is worth keeping, then add `--force`. `node shared/sync.js` on its own only looks.

**A new level:** copy a folder as before, then add its name in `sync.js` to the list of the engine it uses, and to the list for `weather.js` if it has one. The check fails until it is there.

## What is shared

| File here | In the levels | Who has it |
|---|---|---|
| `engine-first.js` | `engine.js` | `level1`, `level2`, `level3`, `page`, `blockout`, `blockout2`, `blockout3` |
| `engine-new-moves.js` | `engine.js` | `level4`, `level5`, `level7`, `blockout4` to `blockout7`, `testroom`, and `level6` once it is there |
| `near.js` | `near.js` | every level |
| `controls.js` | the part of `game.js` from the comment "controls" to the comment "sound" | every level. It is the keyboard, touch and controller code |
| `weather.js` | `weather.js` | `level3`, `level4`, `level7`, `blockout7` |

The lists in [sync.js](sync.js) decide. This table is for reading.

## How the two engines differ, on purpose

Running, jumping, climbing, bouncing, crumbling shelves, knock-offs and the paws that catch an edge are the same. Only `engine-new-moves.js` has:

- **Wall kick:** off walls with `kick`, with a slow slide down them.
- **Squeeze:** through `gaps`, with a flat cat that is lower and slower.
- **Knock it into place:** `pushes`, the floors, walls, ropes and gaps that come and go with them (`after`, `until`, `before`, `wait`), and the lift when something lands where the cat is.

A level on `engine-first.js` can't get these by accident, and the check makes sure it stays that way.

## Still copied, and not checked

- The rest of `game.js`. Levels grew apart there on purpose, in drawing, sounds and reactions. Much of it still looks alike, such as the end screen and the game loop, but sharing it means taking those files apart, which is a bigger change that Matt has to approve first.
- `sprites.js` and `sheet.png`, which some pairs of folders share. The scripts in `art` make them, see the [main README](../README.md#folders).
- `index.html`, which has each level's own text.
