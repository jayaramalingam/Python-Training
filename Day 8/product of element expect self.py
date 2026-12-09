n=[1,2,3,4]
r=[]
for i in range(len(n)):
    p=1
    for j in range(len(n)):
         if i!=j:
            p*=n[j]
    r.append(p)
print(r)