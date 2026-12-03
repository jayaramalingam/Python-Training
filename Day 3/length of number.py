x=int(input("enter a number "))
len = 0
while x>0:
    d=x%10
    len+=1
    x=x//10
print(len)