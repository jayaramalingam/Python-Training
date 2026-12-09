a=[[1, 1, 1],[1, 0, 1],[1, 1, 1]]
rows=[]
cols=[]
for i in range(len(a)):
    for j in range(len(a[0])):
        if a[i][j]==0:
            rows.append(i)
            cols.append(j)
for i in range(len(a)):
    for j in range(len(a[0])):
        if i in rows or j in cols:
            a[i][j]=0
print(a)