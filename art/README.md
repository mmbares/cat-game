# Drawing code

Before editing artwork, follow the mandatory [painting guide](PAINTING-GUIDE.md), [reference register](../docs/art-reference-register.md) and [visual review checklist](../docs/art-review-checklist.md). The commands below describe the existing main-branch painting pipeline; do not assume unfinished painter revisions from other branches are integrated.

Every picture in the game is made by these scripts. Run from the `cat-game` folder. **For a finished level revision, use the scene entry point in the table below, not the raw daylight command.** The daylight commands are construction/reference commands, not the final painted output. They need Python with numpy, opencv-python, matplotlib and Pillow.

    mkdir -p out
    CANVAS=720x400 python3 art/rooms.py
    CANVAS=2208x1024 LEFT=96 python3 art/town.py
    CANVAS=640x360 python3 art/sheet.py
    CANVAS=1696x480 LEFT=36 python3 art/home1.py
    CANVAS=640x360 python3 art/sheet1.py
    CANVAS=2588x560 LEFT=36 python3 art/home2.py
    CANVAS=640x360 python3 art/sheet2.py
    CANVAS=2456x710 LEFT=170 python3 art/house3.py
    CANVAS=1580x830 LEFT=340 python3 art/house4.py
    CANVAS=1630x890 LEFT=230 python3 art/house5.py
    CANVAS=1860x1010 LEFT=60 python3 art/house7.py

The first three make Over the rooftops, the next two make Breakfast time, and the next two make Out the window (home2.py uses yard2.py and green2.py). house3.py makes Curtain call, house4.py makes Behind the walls, house5.py makes The hollow house and house7.py makes The rainy gap: house.png behind the cat, and front.png (walls) and near.png (furniture) over it. Whatever is nearer than the cat goes over it. In a room, paint things from right to left: a thing stands in front of the left side of its right-hand neighbour.

In Curtain call, furniture that the cat jumps up in front of stands back against the wall (set_back in house3.py). Furniture that the cat sits in is solid, with its near half over the cat.

sheet4.py makes the moving things for Behind the walls. It needs only Pillow: `python3 art/sheet4.py`. It writes to `blockout4`, so copy `sheet.png` and `sprites.js` from there to `level4`. sheet5.py makes the sheet for The hollow house: `CANVAS=640x360 python3 art/sheet5.py`. sheet7.py makes the sheet for The rainy gap. It writes to `blockout7`, so copy `sheet.png` and `sprites.js` from there to `level7`.

sheet3.py makes the moving things for Curtain call, both the plain shapes and the painted level. It needs only Pillow: `python3 art/sheet3.py`.

spruce.py paints the broad old spruce, the tree for wherever a yard has to be closed off. It replaced the row of narrow evergreens, which must not come back. trees.py paints trees to choose from. Run `TREE=none` with the home2.py line first, then `CANVAS=440x560 LEFT=-1980 python3 art/trees.py 1234` for the four branch layouts, or `ABCD` for the four kinds of tree.

solid3.py is for things made of several parts, such as the couch. Describe the parts as solid shapes and it works out what is in front of what. Use it instead of painting the parts one over another by hand.

cats.py draws the playable cats: Wonton, Charlie and Biscuit. After a change to one of them, run `CANVAS=640x360 python3 art/catsheet.py`. It puts every pose in `play/cats`, along with the cat in the box and the flattened crawl, and the build swaps those in by name. The levels' own `sheet.png` files keep the ginger cat from cat.py, so a new level needs nothing extra. If a level gets a new cat pose, add it to catsheet.py too. The build stops and says so if one is missing.

How the cat goes with the furniture, in every level:

- Tables, chairs, stools, benches, shelves, counters and cupboards are not solid. The cat walks in front of them, and jumps up in front of them to land on top. `lanes` in `level.js` says where, and how many pixels lower the cat is drawn there, so its paws are below the feet of the furniture.
- Things the cat sits in (couch, armchair, bed) have their near arms and posts in `near.png`, which goes over the cat while it sits there. `near.py` cuts them out of the pictures of Breakfast time and Over the rooftops. Run it again when one of those pictures changes.
- Inside a wall the cat is hidden: it shows through the opening, not over the wall. The opened duct of a vent starts behind the frame of the vent and has no left end.
- Beside a low opening (`LEVEL.gaps`) a cat that sits still is drawn clear of the opening, so the wall never cuts its face (near.js). check/browser.py sits it at both ends of every gap to test this.
- The tree that closes off a yard is the broad old spruce in art/spruce.py, on every level.

## Finished scene entry points (current main)

| Folder | Scene generation command |
|---|---|
| level1 | `python art/mood.py level1` |
| level2 | `python art/mood.py level2` |
| level3 | `python art/mood.py level3` |
| level4 | `python art/mood.py level4` |
| level5 | `CANVAS=1630x890 LEFT=230 python art/house5.py` |
| level7 | `CANVAS=1860x1010 LEFT=60 python art/house7.py` |
| page | `python art/mood.py page` |

Use the corresponding sprite commands above if sprites change; verify generated paths against the approved scope. The mood script can rebuild shared/foreground art as a side effect; inspect the actual changed paths and restore only unauthorized generated output from the verified baseline (never discard another agent's work). The art review must hash the actual background, applicable lighting map, masks, sprites and packed build. Do not run a daylight painter after the final lighting stage.

## Light and weather

Every finished level has a mood of its own, on purpose: Breakfast time is early morning, Out the window bright noon, Curtain call a windy afternoon, Behind the walls a stormy night, and Over the rooftops sunset. The scripts above paint every level in plain daylight. mood.py adds the mood:

    python3 art/mood.py level3 page      only these levels
    python3 art/mood.py                  all five, about 4 minutes

- After a change to a level's picture, run mood.py for it **instead of** home1.py, home2.py, house3.py, house4.py or town.py. It runs them itself, in a folder of its own. Running one of those by hand puts plain daylight back into the level.
- It only changes sky, light and colour, plus things that are only for looks (ceiling lamps, a mirror light, chimney smoke, fallen leaves, puddles). Floors and walls stay where they are.
- It cuts `front.png`, `near.png` and the wall posts in `sheet.png` out of the lit picture again, so nothing that goes over the cat is in another light.
- It leaves the light it used in `check/light`. The level check takes that light off again to look for outlines and stripes.
- The hollow house is not in this list: house5.py paints its golden hour itself, because the low sun shines in through the windows. Run house5.py for it, not mood.py.
- Neither is The rainy gap: house7.py paints it by daylight and puts its own rainy evening on it, with lamps, lit windows and wet ground. It also writes `check/light/level7.png`.
- Rain, lightning and blowing leaves are drawn by the game: `weather.js` in `level3` and `level4` (the same file) and `weather` in their `level.js`. With reduced motion they hang still and there is no lightning.
