# Ren Brown, 1, Maze Generator

import turtle as t
import random as r

pif = r.randint(2,10)


mazze_1 = [pif, pif, 1, pif, 1, pif, pif, 1]
mazze_2 = [1, pif, 1, pif, pif, 1, pif, 1]
mazze_3 = [1, pif, 1, pif, pif, pif, pif, 1]
mazze_4 = [1, pif, 1, pif, 1, pif, pif, 1]
mazze_5 = [1, pif, pif, pif, pif, pif, pif, 1]
print(*mazze_1)
print(*mazze_2)
print(*mazze_3)
print(*mazze_4)
print(*mazze_5)



t.showturtle()
"""row(1, 0)"""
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