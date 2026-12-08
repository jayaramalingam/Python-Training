a=[6,3,8,5,2,0,1,9]
sum=9
for i in range(len(a)):
    for j in range(i + 1, len(a)):
        if a[i] + a[j] == sum:
            print(a[i], ",",a[j])