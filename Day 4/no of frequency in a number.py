a=input("enter a string: ")
k=input("enter k string")
count=0
for i in a:
    if i in k:
        count+=1
print(count)