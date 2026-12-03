n=int(input("Enter a number:"))
count=0
for i in range(n):
    count+=int(i)
if n%count==0:
    print("harshad")
else:
    print("not")