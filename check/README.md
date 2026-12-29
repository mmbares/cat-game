# Level check

Run it after every change to the level, the movement or the picture. It needs only Node, and it changes nothing.

    node check/check.js               everything, on Over the rooftops, about a minute
    node check/check.js level1        the same for Breakfast time, about 10 seconds
    node check/check.js level2        the same for Out the window, about a minute
    node check/check.js level3        the same for Curtain call, about a minute
    node check/check.js --quick       skips the searches, about 2 seconds
    node check/check.js --self-test   breaks the level on purpose in nineteen ways and makes sure each is caught

It ends with PASSED or FAILED. `FAIL` means fix it. `LOOK` means it works, but somebody should decide whether it is good.

| Part | What it makes sure of |
|---|---|
| 1. The level file | Every floor, wall, knock-off, start and return point makes sense, every platform is a real thing with a use, every obstacle has its own reason to be there, things that need room around them have it, and whatever the cat knocks really falls off |
| 2. Hidden edges and walls | The cat cannot stand on a hidden floor, get inside a wall or fall out of the level |
| 3. Getting everywhere | Every floor, rope and knock-off can be reached, and the box can be reached from everywhere |
| 3b. Knocking things into place | In a level where things fall and make a way: each one can be reached from everywhere before it, in order, none can be skipped, and the box can't be reached early. The other searches look at the level with everything down, and part 2 also before anything has fallen |
| 4. Ways through | Every window, skylight and hole works in both directions, shortcuts stay closed, and the cat can't come up through furniture from below (in levels whose rules have a `behind` list) |
| 5. The main route | The saved run still wins, and no jump on it needs perfect timing |
| 6. Empty stretches | Finds long floors with nothing to do, and falls that take long to undo |
| 7. The picture | Once a level is drawn, the picture fits the level, something is drawn under every floor, no shelf is bare, every slanted edge leans the same way, and every floor still shows up in the level's own light. For colours and outlines the light from `light/` (made by art/mood.py) is taken off first |
| 8. Stripes and moving things | Everything that bounces is red and cream striped, nothing else is, and the ending box leans like the houses |
| 9. How hard it is | The level uses only what earlier levels taught, its jumps, timing and falls suit its step in the guide, and wall kicks work without exact timing |

- `rules/` has one file per level, picked by the level's name: ways through, shortcuts, limits and the demo's route. Change it when that level is meant to change.
- `guide.js` holds the numbers from the level design guide: difficulty steps, and the order things are taught in. They hold for every level.
- Wall kicks: the searches kick off any wall that has `kick`. `kicks` in a level's rules lists the climbs that have to work for somebody who presses late or lets go early, and part 9 plays each of them 400 times.
- `solve.js` finds a new run for the demo (`node check/solve.js level1`). Run it only when the route was meant to change.
- `browser.py` plays the finished page with real buttons on desktop and phone sizes. It also stands the cat beside every wall and piece of furniture and fails if the cat is drawn over its front. It also needs Python, Playwright and Chrome.
- `menu.py` tries the front page of the finished build: picking a cat with the mouse, keyboard and controller, every cat in every level, unlocking Charlie and Biscuit, and older saved games. Run `play/build.py` first.

What it cannot tell you: whether a thing is recognizable at a glance, whether a room is cluttered, whether a jump feels good, or whether a level is fun. Those need a person to look.

A new level starts in plain shapes: copy `blockout2` (or `blockout`, for a level that stays inside one house), change `level.js`, and `blocks.js` draws it. Give it a name of its own and its own file in `rules/`, because the check picks the rules by the level's name. `blockout2` is the first layout of Out the window, and the finished level has moved on since, so the check will complain about it as it is. Set `picture` to null in its rules until the art is ready. If the cat goes outside, set `top` in `level.js` to the highest it can ever get: the check then makes sure it never reaches the roofs.

## Art-specific validation

Read the [mandatory painting workflow](../art/PAINTING-GUIDE.md), [reference register](../docs/art-reference-register.md), and [visual review checklist](../docs/art-review-checklist.md) before every art change. In addition to the level and browser checks:

    python3 check/art-scope.py before.png after.png --mask allowed.png
    python3 check/art-scope.py old-light.png new-light.png --mask allowed.png
    python3 check/art-scope.py old-overlay.png new-overlay.png --identical
    python3 check/art-review.py path/to/review.json

The scope checker uses Pillow, already in requirements.txt. A binary mask permits changes on white pixels only; a rectangular scope can instead be specified with repeatable `--rect X0 Y0 X1 Y1` arguments (right and bottom exclusive). Use masks for nonrectangular areas, especially when an object, window or fixture must stay untouched. Output includes changed pixel count, changed bounds and changed pixels outside scope; unexpected changes fail. Use file hashes as well when byte identity is required. Do not use a permissive mask or expand the allowed area to hide an unintended edit.

The review-record checker validates required evidence and artifact freshness, not artistic quality. An unavailable browser, unresolved artistic defect, unapproved reference, incomplete evidence or failed check leaves the review blocked. Keep those facts visible and do not commit or publish the art without explicit approval.
