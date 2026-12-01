# Ren Brown, 1, Maze Generator

import turtle as t
import random as r

ruff = r.randint(1,11)
def istsy():
    pack = []
    for r in ruff:
        print(pack)
"""def row(walls, space):
    space = 0
    space = 0
    walls = 1
    while walls == 1:
        t.penup()
        t.left(45)
        t.forward(25)
        t.right(45)
        t.pendown()
        t.right(90)
        t.forward(25)
    while space == 0:
        t.penup()
        t.forward(25)
"""
t.showturtle()
row(1, 0)
t.exitonclick()

#Note to Self: It's just an invisible square with only one side being shown.

# Row 1 - "0, 0, 1, 0, 1, 0, 0, 1"
# Row 2 - "1, 0, 1, 0, 0, 1, 0, 1"
# Row 3 - "1, 0, 1, 0, 0, 0, 0, 1"
# Row 4 - "1, 0, 1, 0, 1, 0, 0, 1"
# Row 5 - "1, 0, 0, 0, 0, 0, 0, 1"
# Row 6 - "1, 0, 0, 1, 0, 1, 0, 0"

# Column 1 - "1, 0, 1, 1, 1, 1, 1, 1"
# Column 2 - "1, 0, 0, 0, 0, 0, 0, 1"
# Column 3 - "1, 1, 1, 1, 1, 1, 0, 1"
# Column 4 - "1, 0, 0, 0, 0, 0, 1, 1"
# Column 5 - "1, 0, 0, 0, 1, 1, 0, 1"
# Column 6 - "1, 1, 1, 1, 1, 1, 0, 1"