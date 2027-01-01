# Cat game

A cozy 2D platformer about a cat, written in plain JavaScript. It runs in a web browser and has no libraries to install. "Cat game" is a working name.

## Play

- **One level:** double-click `index.html` in its folder.
- **The whole game in one file:** run the build below, then double-click `out/Cat game.html`. It works offline.

Arrow keys or WASD move, Space jumps, and R goes back to the last safe spot. A controller works too. On the front page, pick a cat, then a level. Wonton is there from the start. Charlie joins once you have knocked off 15 different things across the levels, and Biscuit at 30. A level opened on its own always has the ginger cat.

## Mobile and GitHub Pages

The packed game supports touch controls in portrait and landscape; keyboard and controller support are unchanged.
GitHub Pages can publish the same game automatically after validation on `main` once the owner enables it.
See [mobile deployment and shared workflow](docs/mobile-deployment.md) for setup, offline play, testing and release rules.
The Claude artifact instructions below remain in force.

## Shared development workflow

Both Claude and ChatGPT start with [AGENTS.md](AGENTS.md) from current main; [CLAUDE.md](CLAUDE.md) imports it in Claude Code. Follow its task-routing table and [development workflow](docs/development-workflow.md). Use a focused issue/task branch and pull request. Keep the approved [game plan](https://claude.ai/artifact/1EveYW9Wvnd6idGLd6JCCH) as the design authority.

For painting and visual fixes, follow the [painting guide](art/PAINTING-GUIDE.md), [reference register](docs/art-reference-register.md), [environmental art direction](docs/environment-art-direction.md) and [art review gate](docs/art-review-checklist.md). To fix one small thing in a finished picture, use [small art fixes](docs/small-art-fixes.md) instead of the gate. A passing gameplay check is not visual approval. Keep private reference photos and review evidence out of this public repository. The [owner-supplied urban inspiration collection](docs/art-inspiration/urban/README.md) is a specific documentation-only exception, not production artwork.

## Latest build

**[Cat game (latest build)](https://claude.ai/artifact/MgyaEwPxvd5pNWk6AQRpii)** always holds the newest finished game. The front page shows which build it is. Only Matt can open it unless he shares it.

Update it every time a finished change to the game reaches `main`, always at that same link. Matt's OK to merge covers this too:

1. Get the newest `main`, with nothing uncommitted. Never publish from another branch, or one change can wipe out another. Finished work goes into `main` first, and unfinished work stays out.
2. Run the checks below, then `python3 play/build.py`.
3. Publish `out/Cat game.html` as `index.html` of the existing artifact, slug `a78ba507-92b0-4487-85d1-28ddc722d39f`. Look up its live version first and pass that as the base version. Leave out the title to keep it, and use the build number as the label. Never make a second artifact.

A new level appears in the build once it has a line in `LEVELS` in `play/build.py`.

## Folders

| Folder | What it is |
|---|---|
| `level1` | Breakfast time |
| `level2` | Out the window |
| `level3` | Curtain call. `house.png` is behind the cat, and `front.png` holds the parts that go over it: near halves of walls, stairs, gates and the porch post. `near.png` does the same for the near halves of the sofa and the bed, because the cat sits in them |
| `level4` | Behind the walls. `front.png` and `near.png` are the parts of its picture that go over the cat: the near halves of walls, the frames of the vents, and the fronts of solid furniture. In `level3` and `level4`, `weather.js` moves the leaves and the rain |
| `level5` | The hollow house, painted: a house being renovated at golden hour. `things.js` draws what the cat knocks into place, the pigeons and the dust in the light |
| `level7` | The rainy gap, painted: three apartment buildings on a rainy evening. `things.js` draws the pigeons and `weather.js` the rain |
| `page` | Over the rooftops |
| `blockout4` | Level 4, Behind the walls, in plain shapes. Copy it to start a tall house, or a level with squeezing. Its picture has a front layer that goes over the cat |
| `blockout5` | Level 5, The hollow house, in plain shapes: a house being renovated, where ladders, planks, a tool box and a dust sheet are knocked into place. Copy it to start a level where things fall and make a way. What can fall is in `pushes`, and `after`, `until` and `before` say which floors and walls come and go with it |
| `blockout6` | Level 6, The box in the window, in plain shapes: an antique shop after closing. Copy it to start a level with bouncing cloth (`awning`), shelves that fall (`wobbly`), or places that stay covered until the cat gets there (`lids` in `blocks.js`). A thing in `pushes` with `side` is a side trip: the check makes sure the box can be reached without it |
| `blockout7` | Level 7, The rainy gap, in plain shapes: three apartment buildings with two narrow gaps between them, on a rainy evening. Copy it to start a level with wall kicks (`kick` on a wall says which face the cat can kick off) or with solid buildings and only a few open rooms |
| `testroom` | Test room for three new moves: knock it into place, squeeze and wall kick |
| `blockout`, `blockout2` | Levels 1 and 2 in plain shapes. Copy `blockout2` to start a level that goes outside, or `blockout` for one that stays in one house |
| `blockout3` | Level 3, Curtain call, in plain shapes. The stairs are gated off and the way up is outside. Copy it to start a house with two floors, things to climb or a side that shows how deep it is. Its picture has a front layer that goes over the cat |
| `shared` | The code every level has a copy of: the two engines, the controls, the weather and what keeps the cat behind walls. See its [README](shared/README.md) |
| `play` | Packs every level into one file, and swaps in the cat you pick. The list of cats, and how many knock-offs each one needs, is in `play/build.py` |
| `check` | The level check and the browser test. See its [README](check/README.md) |
| `art` | The code that draws everything. See its [README](art/README.md) |

Each folder has its own copy of `near.js`. It keeps the cat from being drawn through walls and furniture. When a level is drawn, give each wall in `level.js` an `edge`: how far its front is drawn past its right side.

Each folder also has its own copy of `engine.js`, in one of two versions, and of the code for the controls in `game.js`. All of these, and `near.js`, come from [shared](shared/README.md). Change them there, then run `node shared/sync.js --write` to copy the change to every level. GitHub fails a pull request when a copy is different. `node check/paws.js` checks that every copy catches an edge in the same way.

`level4` and `blockout4` also share `sheet.png` and `sprites.js`, so copy those too. `level5` and `blockout5` have a sheet of their own, with the builders' things (art/sheet5.py), and so do `level6` and `blockout6`, with the antiques (art/sheet6.py). `level7` and `blockout7` share the one from `blockout4` with an iron and a bowl added (art/sheet7.py), and have the same `weather.js` as `level3` and `level4`.

In `testroom`, `blockout3` and `blockout4`, `flat.png` is only the picture for the card on the front page. In `testroom` and `level4`, `sheet.png` includes the flattened cat, which the scripts in `art` can't redraw yet.

## Build and check

Levels 1 and 2 use the registered art source and updated playable sprites documented in [art/README.md](art/README.md) and the [integration handoff](docs/level1-2-art-integration.md). The inactive Level 2 contextual candidates are preserved separately as WIP and are not packed.

Run these from the top folder. The check needs Node. The rest needs Python 3.

    pip install -r requirements.txt
    python3 play/build.py             # makes out/Cat game.html, which is not kept in the repo
    node check/check.js level1        # also level2, level3, level4, level5, level6, level7, blockout3, blockout4, blockout5, blockout6 or blockout7, or no name for Over the rooftops
    node check/test-room.js           # the test room
    python3 check/browser.py level1   # also level2, level3, level4, level5, level6, level7, blockout3, blockout4, blockout5, blockout6, blockout7 or page; needs Chrome
    python3 check/menu.py             # the front page and the cats, after a build; needs Chrome
