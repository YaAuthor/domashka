#from itertools import *
#
#def F(x, y, z, w):
#    return ((z == x) <= w) and (w <= (y and x))
#
#for x1, x2, x3 in product(range(2), repeat=3):
#    t = [(1, 1, x1, 0), (1, x2, x3, 0), (1, 0, 1, 1)]
#    if len(t) == len(set(t)):
#        for i in permutations('xyzw'):
#            if [F(**dict(zip(i, r))) for r in t] ==[1, 1, 1]:
#                print(''.join(i))


#for n in range(1, 100):
#    x = n
#    s = ''
#    while x > 0:
#        s = str(x % 3) + s
#        x //= 3
#    r = int(s + str(n % 3), 3)
#    if r >= 100:
#        print(r)
#        break


#from itertools import *

#k = 0
#for p in permutations('ЛЕВИОСА'):
#    if p[0] not in 'ЕИОА' and p[3] not in 'ЛВС':
#        k += 1

#print(k)

#from itertools import *

#k = 0
#for s in open('9.txt'):
#    a = [int(x) for x in s.split()]
#    p = [x for x in a if a.count(x) == 2]
#    if len(p) == 2 and len(set(a)) == 5:
#        if any(sum(c) * 2 == sum(a) for c in combinations(a, 3)):
#            k += 1

#print(k)