# Cat game

A cozy 2D platformer about a cat, written in plain JavaScript. It runs in a web browser and has no libraries to install. "Cat game" is a working name.

## Play

- **One level:** double-click `index.html` in its folder.
- **The whole game in one file:** run the build below, then double-click `out/Cat game.html`. It works offline.

Arrow keys or WASD move, Space jumps, and R goes back to the last safe spot. A controller works too. On the front page, pick a cat, then a level. Wonton and Charlie are there from the start. Biscuit joins once you have knocked off 15 different things across the levels. A level opened on its own always has the ginger cat.

## Latest build

**[Cat game (latest build)](https://claude.ai/artifact/MgyaEwPxvd5pNWk6AQRpii)** always holds the newest finished game. The front page shows which build it is. Only Matt can open it unless he shares it.

Update it every time a finished change reaches `main`, always at that same link:

1. Get the newest `main`, with nothing uncommitted. Never publish from another branch, or one change can wipe out another. Finished work goes into `main` first, and unfinished work stays out.
2. Run the checks below, then `python3 play/build.py`.
3. Publish `out/Cat game.html` as `index.html` of the existing artifact, slug `a78ba507-92b0-4487-85d1-28ddc722d39f`. Look up its live version first and pass that as the base version. Leave out the title to keep it, and use the build number as the label. Never make a second artifact.

A new level appears in the build once it has a line in `LEVELS` in `play/build.py`.

## Folders

| Folder | What it is |
|---|---|
| `level1` | Breakfast time |
| `level2` | Out the window |
| `level4` | Behind the walls. `front.png` and `near.png` are the parts of its picture that go over the cat: the near halves of walls, the frames of the vents, and the fronts of solid furniture |
| `page` | Over the rooftops |
| `blockout4` | Level 4, Behind the walls, in plain shapes. Copy it to start a tall house, or a level with squeezing. Its picture has a front layer that goes over the cat |
| `testroom` | Test room for three new moves: knock it into place, squeeze and wall kick |
| `blockout`, `blockout2` | Levels 1 and 2 in plain shapes. Copy `blockout2` to start a level that goes outside, or `blockout` for one that stays in one house |
| `play` | Packs every level into one file, and swaps in the cat you pick. The list of cats, and how many knock-offs Biscuit needs, is in `play/build.py` |
| `check` | The level check and the browser test. See its [README](check/README.md) |
| `art` | The code that draws everything. See its [README](art/README.md) |

Each folder has its own copy of `near.js`, all of them the same. It keeps the cat from being drawn through walls and furniture. When a level is drawn, give each wall in `level.js` an `edge`: how far its front is drawn past its right side.

Each folder has its own copy of `engine.js`. The levels and plain-shape versions share the same one, so copy a change to all five. The test room, `level4` and `blockout4` have a newer one with the three new moves, which the other levels don't have yet.

`level4` and `blockout4` also share `sheet.png` and `sprites.js`, so copy those too.

In `testroom` and `blockout4`, `flat.png` is only the picture for the card on the front page. `sheet.png` includes the flattened cat, which the scripts in `art` can't redraw yet.

## Build and check

Run these from the top folder. The check needs Node. The rest needs Python 3.

    pip install -r requirements.txt
    python3 play/build.py             # makes out/Cat game.html, which is not kept in the repo
    node check/check.js level1        # also level2, level4 or blockout4, or no name for Over the rooftops
    node check/test-room.js           # the test room
    python3 check/browser.py level1   # also level2, level4, blockout4 or page; needs Chrome
    python3 check/menu.py             # the front page and the cats, after a build; needs Chrome
