# from itertools import *
# def F(x, y, z, w):
#     return ((x != y)<= (not(w <= x))) or (not z)
# for a1, a2, a3, a4, a5 in product(range(2), repeat = 5):
#     t = [(a1, 0, 1, 0), (0, a2, a3, 0), (a4, 1, 1, a5)]
#     if len(set(t))==len(t):
#         for i in permutations('xyzw'):
#             if [F(**dict(zip(i,r))) for r in t] == [0, 0, 0]:
#                 print(i)


# for i in range(1000):
#     a = bin(i)[2:]
#     if a[-1] == 0:
#         s = '11' + a + '11'
#     else:
#         s = '1' + a + '00'
#     r = int(s, 2)
#     if r > 95:
#         print(r) 
#         break


# from itertools import *
# a = sorted(product('АКЦЕНТ', repeat = 5))
# for i in range(len(a)):
#     s = ''.join(a[i])
#     p1 = i%2==1
#     p2 = s.count('Т') >= 1
#     p3 = s[0] != 'А' and s[0] != 'Е' and s[0] != 'К'
#     if p1 + p2 + p3 == 3:
#         print(i+1)
#         break

# k = 0

# with open('n9pdg1') as f:

#     for i in f:

#         s = sorted(map(int, i.split()))

#         if len(set(s)) ==5:

#             if (s[0] + s[-1])*2 > sum(s[1:4]):

#                 k += 1
# print(k)


# from itertools import *
# def f(x, y, z, w):
#     return ((x or w)<=y)or (w==z) or y
# for x1, x2, x3, x4 in product(range(2), repeat=4):
#     t = [(1, 0, x1, x2), (x3, 1, 1, 0), (1, x4, 1, 0)]
#     if len(t) == len(set(t)):
#         for i in permutations('xyzw'):
#             if [f(**dict(zip(i, r))) for r in t]==[0, 0, 0]:
#                 p

# from itertools import *
# def f(x, y, z, w):
#     return ((x or w)<= y)or(w==z)or y
# for x1, x2, x3, x4 in product(range(2), repeat=4):
#     t = [(1, 0, x1, x2), (x3, 1, 1, 0), (1, x4, 1, 0)]
#     if len(t) == len(set(t)):
#         for i in permutations('xyzw'):
#             if [f(**dict(zip(i, r))) for r in t]==[0, 0, 0]:
#                 print(i)

# from itertools import *
# def f(x, y, z, w):
#     return ((x==(not y))<= (not(w<= x))) or (not z)
# for x1, x2, x3, x4, x5 in product(range(2), repeat=5):
#     t = [(x1, 0, 1, 0), (0, x2, x3, 0), (x4, 1, 1, x5)]
#     if len(t) == len(set(t)):
#         for i in permutations('xyzw'):
#             if [f(**dict(zip(i, r))) for r in t]==[0, 0, 0]:
#                 print(*i)

# from itertools import *
# def f(x, y, z, w):
#     return (z<=(not(y<=x)))or w
# for x1, x2, x3, x4, x5, x6, x7 in product(range(2), repeat=7):
#     t = [(x1, 1, x2, x3), (x4, x5, 0, 0), (x6, 0, 1, x7)]
#     if len(t) == len(set(t)):
#         for i in permutations('xyzw'):
#             if [f(**dict(zip(i, r))) for r in t]==[0, 0, 0]:
#                 print(i)


# from itertools import *
# def f(x, y, z, w):
#     return ((y <= w)<=x)or (not z)
# for a1, a2, a3, a4, a5, a6, a7 in product(range(2), repeat=7):
#     t = [(a1, a2, 0, 0), (a3, 1, a4, a5), (a6, 0, 1, a7)]
#     if len(t) == len(set(t)):
#         for i in permutations('xyzw'):
#             if [f(**dict(zip(i, r))) for r in t]==[0, 0, 0]:
#                 print(i)


# from itertools import *
# def f(x, y, w, z):
#     return (not(z<=x))or(y<= w)or (not y)
# for a1, a2, a3, a4, a5, a6, a7 in product(range(2), repeat=7):
#     t = [(0, 1, a1, a2), (a3, 0, a4, a5), (1, a6, 0, a7)]
#     if len(t) == len(set(t)):
#         for i in permutations('xyzw'):
#             if [f(**dict(zip(i, r))) for r in t] ==[ 0, 0, 0]:
#                 print(i)








from itertools import *
def f(x, y, z, w):
    return (not(not (x<=(not w)) and z)) and (not(w<=z)) and (x<=(not z))
s = []
for a1, a2, a3, a4, a5 in product(range(2), repeat=5):
        t = [(1, 0, a1, 0), (1, 0, a2, a3), (a4, 1, a5, 1)]
        if len(t)==len(set(t)):
            for i in permutations('xyzw'):
                if [f(**dict(zip(i, r))) for r in t] ==[1, 0, 0]:
                    s.append(i)
print(set(s))
