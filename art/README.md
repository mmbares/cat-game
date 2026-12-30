# Drawing code

Before a new paint pass, follow [the level painting guide](PAINTING-GUIDE.md) for real-world research, room identity, architectural realism, natural platforms, collectible painting and visual QA. All refinements must also complete the [visual acceptance gate](../docs/art-review-checklist.md), using the [reference register](../docs/art-reference-register.md). Correct geometry and materials before environmental lighting and the final grade; derive foreground layers from the lit result. A passing level check is not a visual approval.

## Playable cats

Run `CANVAS=640x360 python3 art/catsheet.py` from the repository root. After drawing the poses this invokes `art/coat.js` with Node and ImageMagick (convert). It finishes each fresh sprite sheet once, using nose positions to align the eyes and whiskers. Run `node art/breakfast-finish.js` followed by `python3 play/build.py` to refresh every player choice, portrait and level preview.

## Breakfast time knock-offs

Run `node art/breakfast-props.js` from the repository root after rebuilding the Level 1 sprite sheet. The script reads the sprite rectangles in `level1/sprites.js` and replaces only the eight knock-off designs. Both mugs use one design. After rebuilding the coats and knock-offs, run `node art/breakfast-finish.js`. It applies the cardboard texture using the empty box from box.py as a mask, draws the toaster and bread, and prepares the three occupied box frames per cat. Run `python3 play/build.py` to pack the game.

## Backgrounds


Breakfast time requires Node and ImageMagick (convert). The painted atlas supplies the surface textures. The daylight settings in level1/level.js place all four windows, the direct light in art/breakfast-windows.js and the airborne dust in level1/game.js. The three horizontal strips join at the arch and the stove. Edit the registration points in breakfast.js when changing the painting. The base cutaway comes from breakfast-frame.png. breakfast-exterior.js paints the dawn sky, roof, chimney, birds, masonry reveals and paving before the contrast pass. The script also builds the sofa overlay and a per-channel light map that records the contrast adjustment. The existing sheet.png supplies the moving sprites. The legacy home1.py and sheet1.py are only needed to reconstruct the old painting.

For Out the window, run `node art/window.js` from the repository root with ImageMagick installed. The three overlapping views of `art/window.png` are registered to the laundry, yard and greenhouse in world coordinates. The script cuts four walk-through openings into the side walls, lights the scene, updates `check/light/level2.png` and copies each foreground post from the finished background through the masks in the existing Level 2 sheet. It copies shared cat and box sprites from the Level 1 sheet and finishes the ambient laundry from `art/window-props.png`. The nine distinct knock-off paintings in `art/window-knocks.png` are registered by `art/window-knocks.js` to their original sprite cells and resting anchors. The greenhouse pot is a leafy basil seedling, distinct from the kitchen flower pot; both greenhouse collectible instances use the same sprite. To regenerate the original sprite masks from scratch, run the legacy home2.py and sheet2.py commands below first.

The details pass in `art/window-details.js` keeps laundry-room ticking distinct from the floral paper in Breakfast time. The greenhouse uses a plain aluminium gable, regular rectangular glazing from `art/window-glass.png`, a hinged vent, suspension chains and a brick plinth. The five tree perches retain the original painted silhouettes with fine bark accents. The laundry appliances use the same front width, and the roof panes show the hedge behind the glazing.
The fence pass in `art/window-fence.js` registers all dog-ear boards to a continuous world-space grid, preserving the clothesline, furniture, foliage and perspective return; grain and dappled light vary independently of board dimensions.

Every picture in the game is made by these scripts. Run them from the `cat-game` folder, in this order. They need Python with numpy, opencv-python, matplotlib and Pillow.

    mkdir -p out
    CANVAS=720x400 python3 art/rooms.py
    CANVAS=2208x1024 LEFT=96 python3 art/town.py
    CANVAS=640x360 python3 art/sheet.py
    node art/breakfast.js
    CANVAS=2588x560 LEFT=36 python3 art/home2.py
    CANVAS=640x360 python3 art/sheet2.py
    node art/window.js
    CANVAS=2456x710 LEFT=170 python3 art/house3.py
    CANVAS=1580x830 LEFT=340 python3 art/house4.py
    CANVAS=1630x890 LEFT=230 python3 art/house5.py
    CANVAS=1860x1010 LEFT=60 python3 art/house7.py

The first three make Over the rooftops, the next one makes Breakfast time, and the next three make Out the window (home2.py uses yard2.py and green2.py). house3.py makes Curtain call, house4.py makes Behind the walls, house5.py makes The hollow house and house7.py makes The rainy gap: house.png behind the cat, and front.png (walls) and near.png (furniture) over it. Whatever is nearer than the cat goes over it. In a room, paint things from right to left: a thing stands in front of the left side of its right-hand neighbour.

In Curtain call, furniture that the cat jumps up in front of stands back against the wall (set_back in house3.py). Furniture that the cat sits in is solid, with its near half over the cat.

sheet4.py makes the moving things for Behind the walls. It needs only Pillow: `python3 art/sheet4.py`. It writes to `blockout4`, so copy `sheet.png` and `sprites.js` from there to `level4`. sheet5.py makes the sheet for The hollow house: `CANVAS=640x360 python3 art/sheet5.py`. sheet7.py makes the sheet for The rainy gap. It writes to `blockout7`, so copy `sheet.png` and `sprites.js` from there to `level7`.

sheet3.py makes the moving things for Curtain call, both the plain shapes and the painted level. It needs only Pillow: `python3 art/sheet3.py`.

spruce.py paints the broad old spruce, the tree for wherever a yard has to be closed off. It replaced the row of narrow evergreens, which must not come back. trees.py paints trees to choose from. Run `TREE=none` with the home2.py line first, then `CANVAS=440x560 LEFT=-1980 python3 art/trees.py 1234` for the four branch layouts, or `ABCD` for the four kinds of tree.

solid3.py is for things made of several parts, such as the couch. Describe the parts as solid shapes and it works out what is in front of what. Use it instead of painting the parts one over another by hand.

cats.py draws the playable cats: Wonton, Charlie and Biscuit. After a change to one of them, run `CANVAS=640x360 python3 art/catsheet.py`. It puts every pose in `play/cats`, along with the cat in the box and the flattened crawl, and the build swaps those in by name. The levels' own `sheet.png` files keep the ginger cat from cat.py, so a new level needs nothing extra. If a level gets a new cat pose, add it to catsheet.py too. The build stops and says so if one is missing.

How the cat goes with the furniture, in every level:

- Tables, chairs, stools, benches, shelves, counters and cupboards are not solid. The cat walks in front of them, and jumps up in front of them to land on top. `lanes` in `level.js` says where, and how many pixels lower the cat is drawn there, so its paws are below the feet of the furniture.
- Things the cat sits in (couch, armchair, bed) have their near arms and posts in `near.png`, which goes over the cat while it sits there. For Breakfast time, `node art/breakfast.js` generates the updated sofa overlay. The legacy `near.py` also writes Level 1’s old overlay when it refreshes Over the rooftops. After running it (including via `mood.py page`), run `node art/breakfast.js` again to restore the painted Level 1 overlay.
- Inside a wall the cat is hidden: it shows through the opening, not over the wall. The opened duct of a vent starts behind the frame of the vent and has no left end.
- Beside a low opening (`LEVEL.gaps`) a cat that sits still is drawn clear of the opening, so the wall never cuts its face (near.js). check/browser.py sits it at both ends of every gap to test this.
- The tree that closes off a yard is the broad old spruce in art/spruce.py, on every level.

## Light and weather

Every finished level has a mood of its own, on purpose: Breakfast time is early morning, Out the window bright noon, Curtain call a windy afternoon, Behind the walls a stormy night, and Over the rooftops sunset. The scripts above paint every level in plain daylight. mood.py adds the mood:

    python3 art/mood.py level3 page      only these levels
    python3 art/mood.py                  all five, about 4 minutes

- After a change to a level's picture, run mood.py for it **instead of** home1.py, home2.py, house3.py, house4.py or town.py. It calls the Node painters directly for Breakfast time and Out the window, and runs the other painters in a folder of its own. Running one of those by hand puts plain daylight back into the level.
- It only changes sky, light and colour, plus things that are only for looks (ceiling lamps, a mirror light, chimney smoke, fallen leaves, puddles). Floors and walls stay where they are.
- It cuts `front.png`, `near.png` and the wall posts in `sheet.png` out of the lit picture again, so nothing that goes over the cat is in another light.
- It leaves the light it used in `check/light`. The level check takes that light off again to look for outlines and stripes.
- The hollow house is not in this list: house5.py paints its golden hour itself, because the low sun shines in through the windows. Run house5.py for it, not mood.py.
- Neither is The rainy gap: house7.py paints it by daylight and puts its own rainy evening on it, with lamps, lit windows and wet ground. It also writes `check/light/level7.png`.
- Rain, lightning and blowing leaves are drawn by the game: `weather.js` in `level3` and `level4` (the same file) and `weather` in their `level.js`. With reduced motion they hang still and there is no lightning.

### Level 2 draft finishing pass

The working Level 2 draft uses `art/window-finish.js` for the raised sash, open reveals, enamel posts, rope, grill, hose and grass before the lighting and foreground masks. `art/window-laundry.js` paints the six butterfly frames and peg cell on the existing sheet. The board sampler from `art/window-fence.js` is shared with the openings. Distant brickwork is registered separately from the foreground grill. Run `node art/window.js` from the repository root.

The next contextual repaint is an incomplete checkpoint. Its three inactive source-painting candidates and exact baseline crop registration notes are in [wip/level2-context/README.md](wip/level2-context/README.md). They are not used by the player or current painter. The current guide and visual acceptance gate still govern the next pass; this draft is not ready for main or release.
