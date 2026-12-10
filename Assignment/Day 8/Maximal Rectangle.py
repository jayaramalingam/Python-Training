a = [["1","0","1","0","0"],
    ["1","0","1","1","1"],
    ["1","1","1","1","1"],
    ["1","0","0","1","0"]]
r = len(a)
c = len(a[0])

h = [0] * c
m = 0
for i in range(r):
    for j in range(c):
        if a[i][j] == "1":
            h[j] += 1
        else:
            h[j] = 0
    for j in range(c):
        w = 0
        for k in range(j, c):
            if h[k] == 0:
                break
            w += 1
            area = w * min(h[j:k+1])
            m = max(m, area)
print(m)