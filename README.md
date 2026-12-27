# Cat game

A cozy 2D platformer about a cat, written in plain JavaScript. It runs in a web browser and has no libraries to install. "Cat game" is a working name.

## Play

- **One level:** double-click `index.html` in its folder.
- **The whole game in one file:** run the build below, then double-click `out/Cat game.html`. It works offline.

Arrow keys or WASD move, Space jumps, and R goes back to the last safe spot. A controller works too.

## Folders

| Folder | What it is |
|---|---|
| `level1` | Breakfast time |
| `level2` | Out the window |
| `page` | Over the rooftops |
| `testroom` | Test room for three new moves: knock it into place, squeeze and wall kick |
| `blockout`, `blockout2` | Levels 1 and 2 in plain shapes. Copy `blockout2` to start a level that goes outside, or `blockout` for one that stays in one house |
| `play` | Packs every level into one file |
| `check` | The level check and the browser test. See its [README](check/README.md) |
| `art` | The code that draws everything. See its [README](art/README.md) |

Each folder has its own copy of `engine.js`. The levels and plain-shape versions share the same one, so copy a change to all five. The test room has a newer one with the three new moves, which the levels don't have yet.

In `testroom`, `flat.png` is only the picture for its card on the front page. `sheet.png` includes the flattened cat, which the scripts in `art` can't redraw yet.

## Build and check

Run these from the top folder. The check needs Node. The rest needs Python 3.

    pip install -r requirements.txt
    python3 play/build.py             # makes out/Cat game.html, which is not kept in the repo
    node check/check.js level1        # also level2, or no name for Over the rooftops
    node check/test-room.js           # the test room
    python3 check/browser.py level1   # also level2 or page; needs Chrome
