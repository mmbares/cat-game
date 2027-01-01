# Drawing code

Before editing artwork, follow the mandatory [painting guide](PAINTING-GUIDE.md), [reference register](../docs/art-reference-register.md) and [visual review checklist](../docs/art-review-checklist.md), or the shorter [small art fixes](../docs/small-art-fixes.md) when the change qualifies. The commands below describe the integrated playable painting pipeline; do not use unfinished candidates as production layers.

## Playable cats

Run `CANVAS=640x360 python3 art/catsheet.py` from the repository root. After drawing the poses this invokes `art/coat.js` with Node and ImageMagick (convert). It finishes each fresh sprite sheet once, using nose positions to align the eyes and whiskers. Run `node art/breakfast-finish.js` followed by `python3 play/build.py` to refresh every player choice, portrait and level preview.

## Breakfast time knock-offs

Run `node art/breakfast-props.js` from the repository root after rebuilding the Level 1 sprite sheet. The script reads the sprite rectangles in `level1/sprites.js` and replaces only the eight knock-off designs. Both mugs use one design. After rebuilding the coats and knock-offs, run `node art/breakfast-finish.js`. It applies the cardboard texture using the empty box from box.py as a mask, draws the toaster and bread, and prepares the three occupied box frames per cat. Run `python3 play/build.py` to pack the game.

## Backgrounds


Breakfast time is made of separate objects. See [Separate objects](#separate-objects) below. Its first painting, in one piece, came from `breakfast.js` with `breakfast-exterior.js`, `breakfast-floor.js` and `breakfast-windows.js`. They are kept as the source of the objects, but they no longer make the level. The daylight settings in level1/level.js still drive the airborne dust in level1/game.js. The existing sheet.png supplies the moving sprites. The legacy home1.py and sheet1.py are only needed to reconstruct the old painting.

Out the window is made of separate objects too. See [Separate objects](#separate-objects). Its first painting, in one piece, came from `node art/window.js --first-painting`, which is kept as the source of the objects and of the moving sprites. Do not run it for a fix, because it would undo later fixes to the objects. This is what it does: the three overlapping views of `art/window.png` are registered to the laundry, yard and greenhouse in world coordinates. The script cuts four walk-through openings into the side walls, lights the scene, updates `check/light/level2.png` and copies each foreground post from the finished background through the masks in the existing Level 2 sheet. It copies shared cat and box sprites from the Level 1 sheet and finishes the ambient laundry from `art/window-props.png`. The nine distinct knock-off paintings in `art/window-knocks.png` are registered by `art/window-knocks.js` to their original sprite cells and resting anchors. The greenhouse pot is a leafy basil seedling, distinct from the kitchen flower pot; both greenhouse collectible instances use the same sprite. To regenerate the original sprite masks from scratch, run the legacy home2.py and sheet2.py commands below first.

The details pass in `art/window-details.js` keeps laundry-room ticking distinct from the floral paper in Breakfast time. The greenhouse uses a plain aluminium gable, regular rectangular glazing from `art/window-glass.png`, a hinged vent, suspension chains and a brick plinth. The five tree perches retain the original painted silhouettes with fine bark accents. The laundry appliances use the same front width, and the roof panes show the hedge behind the glazing.
The fence pass in `art/window-fence.js` registers all dog-ear boards to a continuous world-space grid, preserving the clothesline, furniture, foliage and perspective return; grain and dappled light vary independently of board dimensions.

These are raw construction/source commands, not final scene entry points. Use the finished scene table below for a revision. Python painters require numpy, opencv-python, matplotlib and Pillow; registered Node painters require ImageMagick.

    mkdir -p out
    CANVAS=720x400 python3 art/rooms.py
    CANVAS=2208x1024 LEFT=96 python3 art/town.py
    CANVAS=640x360 python3 art/sheet.py
    CANVAS=1696x480 LEFT=36 python3 art/home1.py  # legacy only; not current playable art
    CANVAS=2588x560 LEFT=36 python3 art/home2.py
    CANVAS=640x360 python3 art/sheet2.py
    CANVAS=2456x710 LEFT=170 python3 art/house3.py
    CANVAS=1580x830 LEFT=340 python3 art/house4.py
    node art/assemble.js level5
    CANVAS=1860x1010 LEFT=60 python3 art/house7.py

The first three make Over the rooftops source art. The legacy home1.py and home2.py commands are for reconstruction only; do not use their raw outputs as the current finished Levels 1/2. house3.py is the first painting of Curtain call, house4.py is the first painting of Behind the walls, house5.py is the first painting of The hollow house and house7.py makes The rainy gap: house.png behind the cat, and front.png (walls) and near.png (furniture) over it. Whatever is nearer than the cat goes over it. In a room, paint things from right to left: a thing stands in front of the left side of its right-hand neighbour.

Curtain call and Behind the walls are now made of separate objects. See [Separate objects](#separate-objects). Their first paintings, in one piece, came from house3.py and house4.py with the light of mood.py. Those scripts are kept as the source of the objects, but a change there no longer reaches the level. `python3 art/mood.py level3 --first-painting` (or `level4`) brings the first painting back and undoes every later fix to the objects, so do not use it for a fix. The hollow house is made of separate objects too. Its first painting is `CANVAS=1630x890 LEFT=230 python3 art/house5.py --first-painting`, with the same warning.

In Curtain call, furniture that the cat jumps up in front of stands back against the wall (set_back in house3.py). Furniture that the cat sits in is solid, with its near half over the cat.

sheet4.py makes the moving things for Behind the walls. It needs only Pillow: `python3 art/sheet4.py`. It writes to `blockout4`, so copy `sheet.png` and `sprites.js` from there to `level4`. sheet5.py makes the sheet for The hollow house: `CANVAS=640x360 python3 art/sheet5.py`. sheet6.py does the same for The box in the window. sheet7.py makes the sheet for The rainy gap. It writes to `blockout7`, so copy `sheet.png` and `sprites.js` from there to `level7`.

sheet3.py makes the moving things for Curtain call, both the plain shapes and the painted level. It needs only Pillow: `python3 art/sheet3.py`. It writes to `blockout3`, so copy `sheet.png` and `sprites.js` from there to `level3`.

spruce.py paints the broad old spruce, the tree for wherever a yard has to be closed off. It replaced the row of narrow evergreens, which must not come back. trees.py paints trees to choose from. Run `TREE=none` with the home2.py line first, then `CANVAS=440x560 LEFT=-1980 python3 art/trees.py 1234` for the four branch layouts, or `ABCD` for the four kinds of tree.

solid3.py is for things made of several parts, such as the couch. Describe the parts as solid shapes and it works out what is in front of what. Use it instead of painting the parts one over another by hand.

cats.py draws the playable cats: Wonton, Charlie and Biscuit. After a change to one of them, run `CANVAS=640x360 python3 art/catsheet.py`. It puts every pose in `play/cats`, along with the cat in the box and the flattened crawl, and the build swaps those in by name. The levels' own `sheet.png` files keep the ginger cat from cat.py, so a new level needs nothing extra. If a level gets a new cat pose, add it to catsheet.py too. The build stops and says so if one is missing.

How the cat goes with the furniture, in every level:

- Tables, chairs, stools, benches, shelves, counters and cupboards are not solid. The cat walks in front of them, and jumps up in front of them to land on top. `lanes` in `level.js` says where, and how many pixels lower the cat is drawn there, so its paws are below the feet of the furniture.
- Things the cat sits in (couch, armchair, bed) have their near arms and posts in `near.png`, which goes over the cat while it sits there. For Breakfast time, `node art/assemble.js level1` cuts the sofa overlay out of the finished picture. Use `python art/near.py page` for the rooftop mask; the legacy no-argument command regenerates both, including the old Level 1 overlay. Do not use it on the current Level 1. `mood.py page` now refreshes only the rooftop mask.
- Inside a wall the cat is hidden: it shows through the opening, not over the wall. The opened duct of a vent starts behind the frame of the vent and has no left end.
- Beside a low opening (`LEVEL.gaps`) a cat that sits still is drawn clear of the opening, so the wall never cuts its face (near.js). check/browser.py sits it at both ends of every gap to test this.
- The tree that closes off a yard is the broad old spruce in art/spruce.py, on every level.

## Separate objects

Breakfast time (`level1`), Out the window (`level2`), Curtain call (`level3`), Behind the walls (`level4`) and The hollow house (`level5`) are built this way. `art/objects/level1` to `level5` hold:

- `room.png`: the place with nothing in it. The wall, panelling and floor behind every object are painted in. In Out the window it is the laundry room, the yard with its fence and paving, the greenhouse, the sky and the view over the fence. In Curtain call it is the house with its empty rooms, windows, stairs, roof and porch, the garden and the sky. In Behind the walls it is the house with its empty rooms, windows, vents in the walls and roof, the yard, the ground and the sky. In The hollow house it is the gutted house with its bare walls, floors, windows and rafters, the ground and the street behind.
- One see-through picture for each object, such as `fridge.png`, with its own soft shadow.
- `layout.json`: the objects from the back to the front, with the place of each one's top left corner in picture pixels.

To fix an object, change only its picture, then run `node art/assemble.js level1` (or `level2`, `level3`, `level4` or `level5`). It needs Node and ImageMagick and takes about a second. For Breakfast time it writes `level1/home.png`, `level1/near.png` and `check/light/level1.png`. For Out the window it writes `level2/yard.png` and `check/light/level2.png`, and cuts the near posts of the open windows into `level2/sheet.png`. For Curtain call it writes `level3/house.png`, and cuts `level3/front.png` and `level3/near.png` out of it again. Behind the walls works the same way in `level4`, and The hollow house in `level5`. `python3 art/mood.py` with the name of the level does the same, except for `level5`, which it does not know.

- The object pictures are a little flatter than the game, because the final contrast goes over the whole level afterwards. Take colors for a repaint from the other pictures in the folder, not from `home.png` or `yard.png`. Curtain call, Behind the walls and The hollow house are the exception: their object pictures have the same colors as `house.png`.
- Sunlight is painted onto the objects and the room (Matt's choice). An object that moves or gets a new picture needs its sunlight painted to match its place. In Out the window, three things belong to the place and not to an object, so `assemble.js` adds them: the slanting rays in the greenhouse, the shade under the tree and the haze behind the fence. In Curtain call the smoke from the chimney and the fallen leaves are pictures of their own. In Behind the walls the lamps are objects, but the rings of light around them are painted on the rooms and on everything they fall on. In The hollow house the low sun through the windows is painted on the same way.
- Where one object stands behind another, the hidden part is only roughly filled in. Paint it properly before moving either of them apart. In Curtain call, Behind the walls and The hollow house the hidden parts are fully painted, also the furniture under its dust sheets, except where a wall of the house covers an object. That bit is missing from the picture: in Curtain call from the hall door, the bedroom door, the cat tower, the dresser and the downspout, and in Behind the walls from the kids' drawers and the vanity. The two vents that come out on the right side of a wall (`bathroom-vent`, `sewing-room-vent`) are cut through the middle, mouth, flange and open cover, and lie over the wall. Only the flange and the cover go over the cat. In The hollow house it is missing from the bricks on the pallet and the foot of the chimney.
- The scaffold in The hollow house is four pictures, because the cat and a sawhorse table stand between its back and front poles: `scaffold-back`, the two decks and `scaffold-front`. Move them together.
- In Curtain call, Behind the walls and The hollow house, what goes over the cat (walls, gates, the porch post, the spruce, the front of the scaffold, the near side of furniture) keeps the shape it has in the see-through part of `front.png` and `near.png`. If one of those objects moves or changes its outline, change that shape too.
- Moving an object here does not move its platform or wall in the level's `level.js`. Change both, and only with an approved layout.
- What the cat knocks off, the toaster, the washing on the line and the ending box are sprites in `sheet.png`, not objects here.

## Finished scene entry points (current main)

| Folder | Scene generation command |
|---|---|
| level1 | `python art/mood.py level1` |
| level2 | `python art/mood.py level2` |
| level3 | `python art/mood.py level3` |
| level4 | `python art/mood.py level4` |
| level5 | `node art/assemble.js level5` |
| level7 | `CANVAS=1860x1010 LEFT=60 python art/house7.py` |
| page | `python art/mood.py page` |

Use the corresponding sprite commands above if sprites change; verify generated paths against the approved scope. The mood script can rebuild shared/foreground art as a side effect; inspect the actual changed paths and restore only unauthorized generated output from the verified baseline (never discard another agent's work). The art review must hash the actual background, applicable lighting map, masks, sprites and packed build. Do not run a daylight painter after the final lighting stage.

## Light and weather

Every finished level has a mood of its own, on purpose: Breakfast time is early morning, Out the window bright noon, Curtain call a windy afternoon, Behind the walls a stormy night, and Over the rooftops sunset. The Python source painters generally create daylight art; the integrated Node painters include their own final lighting. mood.py selects the right pipeline:

    python3 art/mood.py level3 page      only these levels
    python3 art/mood.py                  all five, about 4 minutes

- After a change to a level's picture, run mood.py for it **instead of** home1.py, home2.py, house3.py, house4.py or town.py. It puts Breakfast time, Out the window, Curtain call and Behind the walls together from their objects, and runs the other painters in a folder of its own. Running one of those by hand puts plain daylight back into the level.
- It only changes sky, light and colour, plus things that are only for looks (ceiling lamps, a mirror light, chimney smoke, fallen leaves, puddles). Floors and walls stay where they are.
- It cuts `front.png`, `near.png` and the wall posts in `sheet.png` out of the lit picture again, so nothing that goes over the cat is in another light.
- It leaves the light it used in `check/light`. The level check takes that light off again to look for outlines and stripes.
- The hollow house is not in this list: its golden hour is already in its object pictures, because the low sun shines in through the windows. Run `node art/assemble.js level5` for it, not mood.py.
- Neither is The rainy gap: house7.py paints it by daylight and puts its own rainy evening on it, with lamps, lit windows and wet ground. It also writes `check/light/level7.png`.
- Rain, lightning and blowing leaves are drawn by the game: `weather.js` in `level3` and `level4` (the same file) and `weather` in their `level.js`. With reduced motion they hang still and there is no lightning.

### Level 2 draft finishing pass

The working Level 2 draft uses `art/window-finish.js` for the raised sash, open reveals, enamel posts, rope, grill, hose and grass before the lighting and foreground masks. `art/window-laundry.js` paints the six butterfly frames and peg cell on the existing sheet. The board sampler from `art/window-fence.js` is shared with the openings. Distant brickwork is registered separately from the foreground grill. Run `node art/window.js` from the repository root.

The next contextual repaint is an incomplete checkpoint. Its three inactive source-painting candidates and exact baseline crop registration notes are in [wip/level2-context/README.md](wip/level2-context/README.md). They are not used by the player or current painter. The current guide and visual acceptance gate still govern the next pass; The owner authorized integration of only the existing playable draft as-is, subject to technical validation. The three contextual candidates remain inactive, not visually approved or release-ready. See [integration handoff](../docs/level1-2-art-integration.md).
