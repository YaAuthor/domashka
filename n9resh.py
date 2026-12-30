with open('n9.txt') as f:
    sp=[[int(x) for x in line.split()] for line in f]
for line in sp:
    s = sorted(line)
    if len(set(s)) == 5:
        if 2*(s[0] + s[-1]) > sum(s[1:4]):
            print(sum(s))
            break
