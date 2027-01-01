# First paintings

History, for looking things up: how the levels were first painted in one piece. **Most of these commands undo later fixes.** To change a level, use the [art README](../../art/README.md).

Breakfast time is made of separate objects. See [Separate objects](../../art/README.md#separate-objects) there. Its first painting, in one piece, came from `breakfast.js` with `breakfast-exterior.js`, `breakfast-floor.js` and `breakfast-windows.js`. They are kept as the source of the objects, but they no longer make the level. The daylight settings in level1/level.js still drive the airborne dust in level1/game.js. The existing sheet.png supplies the moving sprites. The legacy home1.py and sheet1.py are only needed to reconstruct the old painting.

Out the window is made of separate objects too. See [Separate objects](../../art/README.md#separate-objects). Its first painting, in one piece, came from `node art/window.js --first-painting`, which is kept as the source of the objects and of the moving sprites. Do not run it for a fix, because it would undo later fixes to the objects. This is what it does: the three overlapping views of `art/window.png` are registered to the laundry, yard and greenhouse in world coordinates. The script cuts four walk-through openings into the side walls, lights the scene, updates `check/light/level2.png` and copies each foreground post from the finished background through the masks in the existing Level 2 sheet. It copies shared cat and box sprites from the Level 1 sheet and finishes the ambient laundry from `art/window-props.png`. The nine distinct knock-off paintings in `art/window-knocks.png` are registered by `art/window-knocks.js` to their original sprite cells and resting anchors. The greenhouse pot is a leafy basil seedling, distinct from the kitchen flower pot; both greenhouse collectible instances use the same sprite. To regenerate the original sprite masks from scratch, run the legacy home2.py and sheet2.py commands below first.

The details pass in `art/window-details.js` keeps laundry-room ticking distinct from the floral paper in Breakfast time. The greenhouse uses a plain aluminium gable, regular rectangular glazing from `art/window-glass.png`, a hinged vent, suspension chains and a brick plinth. The five tree perches retain the original painted silhouettes with fine bark accents. The laundry appliances use the same front width, and the roof panes show the hedge behind the glazing.
The fence pass in `art/window-fence.js` registers all dog-ear boards to a continuous world-space grid, preserving the clothesline, furniture, foliage and perspective return; grain and dappled light vary independently of board dimensions.

These are raw construction/source commands, not final scene entry points. Use the [finished scene commands](../../art/README.md#finished-scene-commands) for a revision. Python painters require numpy, opencv-python, matplotlib and Pillow; registered Node painters require ImageMagick.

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

Curtain call and Behind the walls are now made of separate objects. See [Separate objects](../../art/README.md#separate-objects). Their first paintings, in one piece, came from house3.py and house4.py with the light of mood.py. Those scripts are kept as the source of the objects, but a change there no longer reaches the level. `python3 art/mood.py level3 --first-painting` (or `level4`) brings the first painting back and undoes every later fix to the objects, so do not use it for a fix. The hollow house is made of separate objects too. Its first painting is `CANVAS=1630x890 LEFT=230 python3 art/house5.py --first-painting`, with the same warning.

## Level 2 draft finishing pass

The working Level 2 draft uses `art/window-finish.js` for the raised sash, open reveals, enamel posts, rope, grill, hose and grass before the lighting and foreground masks. `art/window-laundry.js` paints the six butterfly frames and peg cell on the existing sheet. The board sampler from `art/window-fence.js` is shared with the openings. Distant brickwork is registered separately from the foreground grill. Run `node art/window.js` from the repository root.

The next contextual repaint is an incomplete checkpoint. Its three inactive source-painting candidates and exact baseline crop registration notes are in [wip/level2-context/README.md](../../art/wip/level2-context/README.md). They are not used by the player or current painter. The owner authorized integration of only the existing playable draft as-is, subject to technical validation. The three contextual candidates remain inactive, not visually approved or release-ready. See [integration handoff](level1-2-art-integration.md).
