# Drawing code

Every picture in the game is made by these scripts. Run them from the `cat-game` folder, in this order. They need Python with numpy, opencv-python, matplotlib and Pillow.

    mkdir -p out
    CANVAS=720x400 python3 art/rooms.py
    CANVAS=2208x1024 LEFT=96 python3 art/town.py
    CANVAS=640x360 python3 art/sheet.py
    CANVAS=1696x480 LEFT=36 python3 art/home1.py
    CANVAS=640x360 python3 art/sheet1.py
    CANVAS=2588x560 LEFT=36 python3 art/home2.py
    CANVAS=640x360 python3 art/sheet2.py
    CANVAS=2456x710 LEFT=170 python3 art/house3.py

The first three make Over the rooftops, the next two make Breakfast time, the next two make Out the window (home2.py uses yard2.py and green2.py), and the last one makes Curtain call, both the picture behind the cat (house.png) and the parts that go over it (front.png for walls, near.png for furniture). Whatever is nearer than the cat goes over it. Furniture that the cat jumps up in front of stands back against the wall (set_back in house3.py). Furniture that the cat sits in is solid, with its near half over the cat.

sheet3.py makes the moving things for Curtain call, both the plain shapes and the painted level. It needs only Pillow: `python3 art/sheet3.py`.

spruce.py paints the broad old spruce, the tree for wherever a yard has to be closed off. It replaced the row of narrow evergreens, which must not come back. trees.py paints trees to choose from. Run `TREE=none` with the home2.py line first, then `CANVAS=440x560 LEFT=-1980 python3 art/trees.py 1234` for the four branch layouts, or `ABCD` for the four kinds of tree.

solid3.py is for things made of several parts, such as the couch. Describe the parts as solid shapes and it works out what is in front of what. Use it instead of painting the parts one over another by hand.

cats.py draws the playable cats: Wonton, Charlie and Biscuit. After a change to one of them, run `CANVAS=640x360 python3 art/catsheet.py`. It puts every pose in `play/cats`, along with the cat in the box and the flattened crawl, and the build swaps those in by name. The levels' own `sheet.png` files keep the ginger cat from cat.py, so a new level needs nothing extra. If a level gets a new cat pose, add it to catsheet.py too. The build stops and says so if one is missing.
