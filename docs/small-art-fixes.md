# Small art fixes

The short route for fixing one thing in a finished picture. It replaces the full [art review protocol](art-review-checklist.md) for the fixes described here: no JSON review record, no second render, no hashes and no separate style-reference approval. The picture as it is on `main` is the reference.

## Is it a small fix?

Use this page only if every line is true. Otherwise use the full protocol.

- It corrects something already in the picture: a stray line, a gap, a wrong edge, a floating or clipped part, a color that doesn't match its neighbors, or one object that is hard to recognize.
- It touches one object, or one small area, in one level.
- Floors, walls, collisions, sprite positions and sizes, the cat, the camera and the level's light all stay as they are.
- It needs no new design choice from Matt. If there is more than one sensible way for it to look, show the options first.

Repainting a room, a whole group of furniture, a building or a level is not a small fix. Neither is anything that changes the level's light or mood.

## Steps

1. **Look first.** Find the fault in the actual game, not only in the PNG. Before editing, write down the level, what is wrong, and the rectangle you may change, in image pixels. Include the object's own shadow. Image x is world x minus `left` in the level's `level.js`, which is usually negative.
2. **Keep the old picture.** Copy every layer the fix could touch, such as the scene, `front.png`, `near.png`, `sheet.png` and the level's file in `check/light`, into `review-private/`, which Git ignores:

       mkdir -p review-private
       git show HEAD:level3/house.png > review-private/before.png

3. **Fix the cause in the drawing code**, never by hand on the finished PNG. In Breakfast time, Out the window, Curtain call and Behind the walls, fix the object's own picture in `art/objects/level1`, `level2`, `level3` or `level4` instead ([how](../art/README.md#separate-objects)). If an earlier correction caused the fault, remove that correction instead of painting over it. Keep to the [painting guide](../art/PAINTING-GUIDE.md): same depth direction, materials and light as the things around it, with no red and cream stripes unless it bounces.
4. **Redraw with the level's finished-scene command** in the [art README](../art/README.md#finished-scene-entry-points-current-main). A raw daylight painter would undo the level's mood. Put back any file the command changed that has nothing to do with the fix, but only if the change is yours.
5. **Check that nothing else moved.** Compare each layer that changed with its old copy:

       python check/art-scope.py review-private/before.png level3/house.png --rect X0 Y0 X1 Y1

   It must report no pixels outside the rectangle. If it does, find out why. Don't widen the rectangle to make it pass. If the fix really needs more room, say so in the handoff.
6. **Run the checks** for that level, then rebuild:

       node check/check.js level3
       python check/browser.py level3
       python play/build.py

7. **Look again in the game,** at normal size, with the cat beside, behind and on top of the object where it can go there. Check for clipping, floating, doubled outlines and seams.
8. **Look for the same mistake in every finished level.** List what you find. Fix those too only if Matt's request covers them.

## Handoff

Give Matt this, in the task or the pull request:

- One sentence on what was wrong, what caused it and what changed.
- Three pictures: before, after, and after in the game with the cat near it. Pictures of the game's own art may go in a public pull request. Private photos and reference pictures may not.
- The results of steps 5 and 6, and what step 8 found.

Matt decides whether it looks right. Passing checks don't decide that. The fix goes into a pull request by default, and merging still needs Matt's OK ([AGENTS.md](../AGENTS.md)).

## When to stop and switch

Move to the full protocol, and tell Matt, if the fix needs a change to layout or light, if it spreads past the one object or area, or if the second try still looks wrong. A fault that keeps coming back has a cause that a small fix won't reach.
