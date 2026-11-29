from itertools import *

def F(x, y, z, w):
    return ((z == x) <= w) and (w <= (y and x))

for x1, x2, x3 in product(range(2), repeat=3):
    t = [
        (1, 1, x1, 0),
        (1, x2, x3, 0),
        (1, 0, 1, 1)
    ]
    if len(t) == len(set(t)):
        for i in permutations('xyzw'):
            if [F(**dict(zip(i, r))) for r in t] ==:
                print(''.join(i))