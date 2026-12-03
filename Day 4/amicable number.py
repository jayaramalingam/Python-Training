a=int(input("Enter an number: "))
b=int(input("Enter an number: "))
sum=0
for i in range(1,a):
    if a%i==0:
        sum+=i
sum2=0
for i in range(1,b):
    if b%i==0:
        sum2+=i

if sum==b and sum2==a:
    print(a,"and",b,"amicable")
else:
    print(a,"and",b,"not amicable")
    