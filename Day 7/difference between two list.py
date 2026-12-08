a=[12,34,23,54,11]
b=[54,22,16,34,54]
diff1=[]
diff2=[]
for i in a:
    if i not in b:
        diff1.append(i)
for i in b:
    if i not in a:
        diff2.append(i)
print(diff1)
print(diff2)