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

The first three make Over the rooftops, the next two make Breakfast time, and the last two make Out the window (home2.py uses yard2.py and green2.py).

trees.py paints trees to choose from. Run `TREE=none` with the home2.py line first, then `CANVAS=440x560 LEFT=-1980 python3 art/trees.py 1234` for the four branch layouts, or `ABCD` for the four kinds of tree.

solid3.py is for things made of several parts, such as the couch. Describe the parts as solid shapes and it works out what is in front of what. Use it instead of painting the parts one over another by hand.

cats.py draws Charlie, whose design is final, and the Wonton designs still being chosen between: `python3 art/cats.py` puts every pose in `out/cats`. The game still uses the ginger cat from cat.py.
