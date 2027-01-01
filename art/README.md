# Drawing code

For looking up commands. What to do is in the [painting guide](PAINTING-GUIDE.md).

## Finished scene commands

| Folder | Scene generation command |
|---|---|
| level1 | `python art/mood.py level1` |
| level2 | `python art/mood.py level2` |
| level3 | `python art/mood.py level3` |
| level4 | `python art/mood.py level4` |
| level5 | `node art/assemble.js level5` |
| level7 | `CANVAS=1860x1010 LEFT=60 python art/house7.py` |
| page | `python art/mood.py page` |

Use the corresponding sprite commands above if sprites change; check which files they write. The mood script can rebuild shared/foreground art as a side effect; look at which files changed, and put back what has nothing to do with your change. Do not run a daylight painter after the final lighting stage.

## Playable cats

Run `CANVAS=640x360 python3 art/catsheet.py` from the repository root. After drawing the poses this invokes `art/coat.js` with Node and ImageMagick (convert). It finishes each fresh sprite sheet once, using nose positions to align the eyes and whiskers. Run `node art/breakfast-finish.js` followed by `python3 play/build.py` to refresh every player choice, portrait and level preview.

## Breakfast time knock-offs

Run `node art/breakfast-props.js` from the repository root after rebuilding the Level 1 sprite sheet. The script reads the sprite rectangles in `level1/sprites.js` and replaces only the eight knock-off designs. Both mugs use one design. After rebuilding the coats and knock-offs, run `node art/breakfast-finish.js`. It applies the cardboard texture using the empty box from box.py as a mask, draws the toaster and bread, and prepares the three occupied box frames per cat. Run `python3 play/build.py` to pack the game.

## Sprites, helpers and the cat

How the first paintings were made, before the levels were cut into objects, is in [first paintings](../docs/reference/first-paintings.md). Those commands undo later fixes, so never use them for one.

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
