with open('c.txt') as f:
    a = [int(x) for x in f]

vby = min(x for x in a if x % 33 == 0 and x > 0)
k = 0
mx = -10**10

for i in range(len(a) - 1):
    v = a[i]
    b = a[i + 1]
    if v != b and abs(v - b) % vby == 0:
        k += 1
        mx = max(mx, v + b)

print(k, mx)