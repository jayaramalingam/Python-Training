a=[43,0,0,55,33]
zero=[]
non_zero=[]
for i in a:
    if i!=0:
        non_zero.append(i)
    else:
        zero.append(i)
list1=non_zero+zero
print(list1)
