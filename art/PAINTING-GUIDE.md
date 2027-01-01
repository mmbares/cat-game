# Painting guide

## Small fix

For one object, or one small area, in one level: a stray line, a gap, a wrong edge, something floating or clipped, a color that doesn't match, an object that is hard to recognize. Layout, light, sprites and the cat stay as they are, and it needs no new design choice. Anything else is a redesign: read on below.

1. **Look at it in the game** and find the cause:

       python check/look.py level3 --object fridge

   It shows the place before and after, with the cat beside, behind and on top. Use `--rect X0 Y0 X1 Y1` for an area, in pixels of the level's picture.
2. **Fix the cause in the source,** never in the finished picture. If an earlier correction caused the fault, remove that instead of painting over it.

   | Level | Source | Then run |
   |---|---|---|
   | `level1` to `level5` | the object's picture in `art/objects/<level>` | `node art/assemble.js <level>` |
   | `level7` | `art/house7.py` | `CANVAS=1860x1010 LEFT=60 python art/house7.py` |
   | `page` | `art/town.py` | `python art/mood.py page` |

   Match the things around it: depth direction, grain, edges, shadow and light. In `level1` and `level2` take colors from the other object pictures, because the final contrast comes afterwards.
3. **Look again** with the same command. Check for clipping, floating, doubled outlines and seams. Look for the same mistake in the other finished levels, and list what you find. Fix those only if the request covers them.
4. **Open the pull request** with these lines. GitHub checks the rest.

       Art-change: small
       Looked at: where in the game, and how it looks with the cat there
       Same fault elsewhere: what you found

   In `level1` to `level5` only the changed object may look different. For `room.png`, `level7` and `page`, add `Art-scope: level7 X0 Y0 X1 Y1`, as small as the fix and its shadow. Decide it before painting, and don't widen it to get a pass.

5. **Show Matt the before and after,** in your reply and not only as a link. `python check/art.py` writes them to `out/art`, labeled and sized for a phone. GitHub puts the same pictures in a comment on the pull request.

**You are done reading.** If the second try still looks wrong, or the fix spreads, stop and tell Matt.

## Redesign or repaint

Work in this order. [Painting notes](../docs/reference/painting-notes.md) explain each point, with the mistakes that taught it; look one up when you need it. Commands are in the [art README](README.md).

1. **Agree on what changes.** Matt has approved the layout and the scope, and picked or confirmed the painted example to match. The newest picture is not automatically approved. Keep what already works: shapes, arrangement and details Matt liked.
2. **Plan a real place.** For a new room or construction, look at real photos for how it is built; they stay private. Give the place its own materials and purpose. For streets, houses and outdoor scenes, use the [environmental art direction](../docs/environment-art-direction.md). List every platform, wall, window, knock-off and sprite with its exact place before painting.
3. **Build solid things.** One depth direction, like `\____\`, never `\____/`. Measure two depth edges nearby and keep them parallel. Draw furniture with several parts as solid shapes (`solid3.py`), the far object whole before the near one, with no slits, floating feet or cut-off doors. Buildings are solid from roof to street, with roofs, walls and windows on the same angle. Feet touch the ground, and tops sit exactly on the landing.
4. **Keep repeats regular.** Tiles, boards, bricks and wallpaper run on one grid across the whole surface, also behind things. Vary the grain, not the size.
5. **Match the finish, not only the color:** grain, edge softness, highlights and outline weight of the approved levels. No flat vector fills or even noise. Glass, wood, metal, cloth and plants each look like themselves.
6. **Paint before the light.** Put new things in before the level's light and final color, then run the finished-scene command. Never paint unlit things over lit art, light twice, or change the light data to hide a mismatch. Shadows and reflected light continue across neighbors.
7. **Keep the game readable.** Landings stand out without markers and stay free of clutter. The cat is hidden behind what is nearer and never cut through. Knock-offs fit their place, are recognizable at game size, match the scene, and are not also painted into the background. Only bounce things are red and cream striped.
8. **Look at it whole.** Full picture, game size and close up; the cat on both sides, on top and moving; things falling. Fix what you find before handing over.

### Pull request lines

Use `Art-change: redesign` (objects or a region) or `repaint` (a whole place or level), the two lines from the small fix, and one line for each of these. Say what you compared and what you saw. Leave a line empty if it isn't done: the check then fails, which is right.

    Art-scope: level3 X0 Y0 X1 Y1        one line per area, or "level3 whole" if Matt approved that
    Approved reference: the painted example, its commit, and where Matt approved it and the scope
    Style:
    Perspective:
    Lighting:
    Joins:                               repeats, edges, masks, parts that meet
    Sprites made with:                   only if sprites or cats changed: the commands, run twice with the same result
    Layout-approved:                     only if the layout changed too: where Matt approved it

Private photos don't go in the pull request. Say that they exist, and show them to Matt another way.

## What GitHub checks, and what it can't

It checks that nothing changed outside the scope, that the drawing code makes exactly the committed pictures, that the layout stayed the same, that the lines are there, and that the level, browser and build checks pass. It shows before and after pictures in a comment on the pull request. It can't see whether something looks right, whether a line is true, or whether Matt approved. You look, and Matt decides.
