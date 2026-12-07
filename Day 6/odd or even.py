n=[1,2,3,4,5,6,7,8,9]
x=[]
for i in range(0,len(n)):
    x.append(f"{i}-even" if n[i]%2==0 else f"{i}-odd")
print(x)
