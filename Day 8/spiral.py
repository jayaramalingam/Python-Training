m=[[1, 2, 3], [4, 5, 6], [7, 8, 9]]
r=[]
while m:
    r+=m.pop(0)
    m=[*zip(*m)][::-1]
print(r)